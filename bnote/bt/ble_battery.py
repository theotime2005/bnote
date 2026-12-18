"""
 bnote project
 Author : Eurobraille
 Licence : Ce fichier est libre de droit. Vous pouvez le modifier et le redistribuer à votre guise.

Battery level of the bnote published as a Bluetooth Low Energy Battery Service
(GATT service 0x180F, characteristic "Battery Level" 0x2A19).

The braille link with the screen readers uses Bluetooth classic (RFCOMM) and the
Esys protocol, which the operating systems never read: computers and phones only
show the battery of a Bluetooth device through a standard profile. This module
adds this standard BLE service next to the RFCOMM link, through the D-Bus API
of BlueZ:
  - a GATT application (org.bluez.GattManager1.RegisterApplication),
  - a connectable LE advertisement announcing the service
    (org.bluez.LEAdvertisingManager1.RegisterAdvertisement).

BleBatteryService runs its own asyncio loop in a daemon thread; its public
methods can be called from any thread. A failure is logged and never stops
the bnote.

Standalone test on a bnote (bnote application stopped):
    python3 -m bnote.bt.ble_battery --level 42
    python3 -m bnote.bt.ble_battery --cycle   # level changes every 10 seconds
"""

import argparse
import asyncio
import threading
import time
from typing import Any, Callable, Dict, List, Optional

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusObjectManagerInterfaceAsync,
    dbus_method_async,
    dbus_property_async,
    sd_bus_open_system,
)

from bnote.debug.colored_log import ColoredLogger, BT_THREAD_LOG

log = ColoredLogger(__name__)
log.setLevel(BT_THREAD_LOG)

BLUEZ_SERVICE = "org.bluez"
DEFAULT_ADAPTER_PATH = "/org/bluez/hci0"
APPLICATION_PATH = "/org/bnote/ble"
SERVICE_PATH = APPLICATION_PATH + "/service0"
CHARACTERISTIC_PATH = SERVICE_PATH + "/char0"
ADVERTISEMENT_PATH = "/org/bnote/advertisement0"

BATTERY_SERVICE_UUID = "0000180f-0000-1000-8000-00805f9b34fb"
BATTERY_SERVICE_SHORT_UUID = "180F"
BATTERY_LEVEL_UUID = "00002a19-0000-1000-8000-00805f9b34fb"
# Appearance "Generic: Computer" (0x0080), see the Bluetooth Assigned Numbers.
APPEARANCE_GENERIC_COMPUTER = 0x0080


def clamp_level(level) -> int:
    """Battery level as expected by the Battery Level characteristic (0-100)."""
    return max(0, min(100, int(level)))


# --------------------------------------------------------------------------
# Objects exported by the bnote (called by BlueZ).
# --------------------------------------------------------------------------


class GattApplication(DbusObjectManagerInterfaceAsync):
    """Root of the GATT application: BlueZ reads its objects with GetManagedObjects."""


class BatteryGattService(
    DbusInterfaceCommonAsync, interface_name="org.bluez.GattService1"
):
    @dbus_property_async("s", property_name="UUID")
    def uuid(self) -> str:
        return BATTERY_SERVICE_UUID

    @dbus_property_async("b", property_name="Primary")
    def primary(self) -> bool:
        return True

    @dbus_property_async("ao", property_name="Includes")
    def includes(self) -> List[str]:
        return []


class BatteryLevelCharacteristic(
    DbusInterfaceCommonAsync, interface_name="org.bluez.GattCharacteristic1"
):
    def __init__(self, level: int) -> None:
        super().__init__()
        self._value = bytes([clamp_level(level)])
        self._notifying = False

    @dbus_property_async("s", property_name="UUID")
    def uuid(self) -> str:
        return BATTERY_LEVEL_UUID

    @dbus_property_async("o", property_name="Service")
    def service(self) -> str:
        return SERVICE_PATH

    @dbus_property_async("as", property_name="Flags")
    def flags(self) -> List[str]:
        return ["read", "notify"]

    @dbus_property_async("ay", property_name="Value")
    def value(self) -> bytes:
        return self._value

    @value.setter_private
    def _set_value(self, value: bytes) -> None:
        self._value = value

    @dbus_property_async("b", property_name="Notifying")
    def notifying(self) -> bool:
        return self._notifying

    @notifying.setter_private
    def _set_notifying(self, value: bool) -> None:
        self._notifying = value

    @dbus_method_async("a{sv}", "ay", method_name="ReadValue")
    async def read_value(self, options: Dict[str, Any]) -> bytes:
        log.debug(f"BLE battery level read: {self._value[0]}%")
        return self._value

    @dbus_method_async(method_name="StartNotify")
    async def start_notify(self) -> None:
        log.info("BLE battery level: notifications started")
        await self.notifying.set_async(True)

    @dbus_method_async(method_name="StopNotify")
    async def stop_notify(self) -> None:
        log.info("BLE battery level: notifications stopped")
        await self.notifying.set_async(False)

    async def update_level(self, level: int) -> None:
        value = bytes([clamp_level(level)])
        if value == self._value:
            return
        # Setting the property emits PropertiesChanged: BlueZ notifies the
        # devices that subscribed to the characteristic.
        await self.value.set_async(value)


class BatteryAdvertisement(
    DbusInterfaceCommonAsync, interface_name="org.bluez.LEAdvertisement1"
):
    @dbus_property_async("s", property_name="Type")
    def type(self) -> str:
        # "peripheral": connectable advertisement.
        return "peripheral"

    @dbus_property_async("as", property_name="ServiceUUIDs")
    def service_uuids(self) -> List[str]:
        return [BATTERY_SERVICE_SHORT_UUID]

    @dbus_property_async("q", property_name="Appearance")
    def appearance(self) -> int:
        return APPEARANCE_GENERIC_COMPUTER

    @dbus_property_async("as", property_name="Includes")
    def includes(self) -> List[str]:
        # BlueZ adds the adapter name (the Bluetooth name of the bnote).
        return ["local-name"]

    @dbus_method_async(method_name="Release")
    async def release(self) -> None:
        log.info("BLE advertisement released by BlueZ")


# --------------------------------------------------------------------------
# BlueZ interfaces used by the bnote (proxies).
# --------------------------------------------------------------------------


class BluezGattManager(
    DbusInterfaceCommonAsync, interface_name="org.bluez.GattManager1"
):
    @dbus_method_async("oa{sv}", method_name="RegisterApplication")
    async def register_application(self, path: str, options: Dict[str, Any]) -> None:
        raise NotImplementedError

    @dbus_method_async("o", method_name="UnregisterApplication")
    async def unregister_application(self, path: str) -> None:
        raise NotImplementedError


class BluezLEAdvertisingManager(
    DbusInterfaceCommonAsync, interface_name="org.bluez.LEAdvertisingManager1"
):
    @dbus_method_async("oa{sv}", method_name="RegisterAdvertisement")
    async def register_advertisement(self, path: str, options: Dict[str, Any]) -> None:
        raise NotImplementedError

    @dbus_method_async("o", method_name="UnregisterAdvertisement")
    async def unregister_advertisement(self, path: str) -> None:
        raise NotImplementedError


# --------------------------------------------------------------------------
# Service used by the bnote application.
# --------------------------------------------------------------------------


class BleBatteryService:
    """
    Battery Service published in BLE.

    Call start() once, then set_level() whenever the level changes, and stop()
    when the bnote stops. All methods can be called from any thread.
    """

    def __init__(
        self,
        initial_level: int = 0,
        adapter_path: str = DEFAULT_ADAPTER_PATH,
        bus_factory: Callable[[], Any] = sd_bus_open_system,
    ):
        self._adapter_path = adapter_path
        self._bus_factory = bus_factory
        self._lock = threading.Lock()
        self._level = clamp_level(initial_level)
        self._thread: Optional[threading.Thread] = None
        self._loop: Optional[asyncio.AbstractEventLoop] = None
        self._stop_event: Optional[asyncio.Event] = None
        self._characteristic: Optional[BatteryLevelCharacteristic] = None
        # Exported D-Bus objects: they must stay referenced while exported.
        self._exported_objects = []
        self._stop_requested = threading.Event()
        # Set once BlueZ accepted the service, or once it failed (see error).
        self.ready = threading.Event()
        self.error: Optional[BaseException] = None

    @property
    def level(self) -> int:
        with self._lock:
            return self._level

    def start(self):
        if self._thread is not None:
            return
        self._thread = threading.Thread(
            target=self._run, name="BleBatteryService", daemon=True
        )
        self._thread.start()

    def stop(self, timeout: float = 5.0):
        self._stop_requested.set()
        with self._lock:
            loop = self._loop
        if loop is not None:
            try:
                loop.call_soon_threadsafe(self._wake_up)
            except RuntimeError:
                # The loop is already closed.
                pass
        if self._thread is not None:
            self._thread.join(timeout)
            self._thread = None

    def set_level(self, level: int):
        """Battery level in percent (0-100)."""
        level = clamp_level(level)
        with self._lock:
            if level == self._level:
                return
            self._level = level
            loop, characteristic = self._loop, self._characteristic
        log.info(f"BLE battery level: {level}%")
        if loop is None or characteristic is None:
            # Not registered yet: the level is published at registration.
            return
        try:
            asyncio.run_coroutine_threadsafe(characteristic.update_level(level), loop)
        except RuntimeError:
            # The loop has just stopped (BLE not available).
            pass

    def _wake_up(self):
        if self._stop_event is not None:
            self._stop_event.set()

    def _run(self):
        try:
            asyncio.run(self._main())
        except Exception as error:  # the bnote must keep working without BLE
            self.error = error
            log.error(f"BLE battery service unavailable: {error!r}")
        finally:
            with self._lock:
                self._characteristic = None
                self._loop = None
            self._exported_objects = []
            self.ready.set()

    async def _main(self):
        self._stop_event = asyncio.Event()
        with self._lock:
            self._loop = asyncio.get_running_loop()
        if self._stop_requested.is_set():
            return

        bus = self._bus_factory()
        characteristic = self._export_objects(bus)
        gatt_manager = BluezGattManager.new_proxy(
            BLUEZ_SERVICE, self._adapter_path, bus
        )
        advertising_manager = BluezLEAdvertisingManager.new_proxy(
            BLUEZ_SERVICE, self._adapter_path, bus
        )

        await gatt_manager.register_application(APPLICATION_PATH, {})
        try:
            await advertising_manager.register_advertisement(ADVERTISEMENT_PATH, {})
            try:
                with self._lock:
                    self._characteristic = characteristic
                    level = self._level
                # Level set during the registration.
                await characteristic.update_level(level)
                log.info("BLE battery service registered")
                self.ready.set()
                if not self._stop_requested.is_set():
                    await self._stop_event.wait()
            finally:
                with self._lock:
                    self._characteristic = None
                await self._unregister(
                    advertising_manager.unregister_advertisement, ADVERTISEMENT_PATH
                )
        finally:
            await self._unregister(
                gatt_manager.unregister_application, APPLICATION_PATH
            )
        log.info("BLE battery service stopped")

    def _export_objects(self, bus) -> BatteryLevelCharacteristic:
        application = GattApplication()
        application.export_to_dbus(APPLICATION_PATH, bus)
        service = BatteryGattService()
        application.export_with_manager(SERVICE_PATH, service, bus)
        characteristic = BatteryLevelCharacteristic(self.level)
        application.export_with_manager(CHARACTERISTIC_PATH, characteristic, bus)
        advertisement = BatteryAdvertisement()
        advertisement.export_to_dbus(ADVERTISEMENT_PATH, bus)
        self._exported_objects = [
            bus,
            application,
            service,
            characteristic,
            advertisement,
        ]
        return characteristic

    @staticmethod
    async def _unregister(unregister, path: str):
        try:
            await unregister(path)
        except Exception as error:
            log.warning(f"BLE unregister {path}: {error!r}")


# --------------------------------------------------------------------------
# Standalone test.
# --------------------------------------------------------------------------


def main():
    parser = argparse.ArgumentParser(
        description="Test of the BLE battery service of the bnote."
    )
    parser.add_argument(
        "--level", type=int, default=50, help="battery level to publish (0-100)"
    )
    parser.add_argument(
        "--cycle", action="store_true", help="change the level every 10 seconds"
    )
    parser.add_argument(
        "--adapter",
        default=DEFAULT_ADAPTER_PATH,
        help="BlueZ adapter (default: %(default)s)",
    )
    args = parser.parse_args()

    level = clamp_level(args.level)
    service = BleBatteryService(initial_level=level, adapter_path=args.adapter)
    service.start()
    if not service.ready.wait(15):
        print("Erreur : BlueZ ne répond pas.")
        service.stop()
        return 1
    if service.error:
        print(f"Erreur : {service.error!r}")
        return 1
    print(f"Service Batterie BLE actif ({level} %). Ctrl+C pour arrêter.")
    try:
        while True:
            time.sleep(10)
            if args.cycle:
                level = level - 10 if level >= 10 else 100
                service.set_level(level)
                print(f"Niveau publié : {level} %")
    except KeyboardInterrupt:
        pass
    finally:
        service.stop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
