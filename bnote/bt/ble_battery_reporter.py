"""
 bnote project
 Author : Eurobraille
 Licence : Ce fichier est libre de droit. Vous pouvez le modifier et le redistribuer à votre guise.

Keeps the BLE Battery Service (see ble_battery.py) up to date with the battery
level measured by the STM32.
"""

import time
from typing import Callable

from bnote.bt.ble_battery import BleBatteryService
from bnote.debug.colored_log import ColoredLogger, BT_THREAD_LOG
from bnote.stm32 import stm32_keys
from bnote.stm32.braille_device_characteristics import (
    BrailleDeviceCharacteristics,
    braille_device_characteristics,
)
from bnote.stm32.stm32_protocol import Stm32Frame

log = ColoredLogger(__name__)
log.setLevel(BT_THREAD_LOG)


class BleBatteryReporter:
    """
    Asks the STM32 for the battery state periodically (it only sends it on
    request) and publishes the level in BLE.

    update() is meant to be called from the main loop of the bnote: it never
    blocks. The BLE service is only started once a first measure is known, so
    that no wrong level is ever announced.
    """

    # Period of the battery requests to the STM32 (seconds).
    REQUEST_PERIOD = 60

    def __init__(
        self,
        put_in_stm32_tx_queue: Callable[[Stm32Frame], None],
        characteristics: BrailleDeviceCharacteristics = braille_device_characteristics,
        service_factory: Callable[..., BleBatteryService] = BleBatteryService,
        clock: Callable[[], float] = time.monotonic,
    ):
        self._put_in_stm32_tx_queue = put_in_stm32_tx_queue
        self._characteristics = characteristics
        self._service_factory = service_factory
        self._clock = clock
        self._next_request = None
        self._service = None

    def update(self):
        self._request_battery_if_needed()
        level = self._measured_level()
        if level is None:
            return
        if self._service is None:
            self._service = self._service_factory(initial_level=level)
            self._service.start()
        else:
            self._service.set_level(level)

    def stop(self):
        if self._service is not None:
            self._service.stop()
            self._service = None

    def _request_battery_if_needed(self):
        now = self._clock()
        if self._next_request is not None and now < self._next_request:
            return
        self._next_request = now + self.REQUEST_PERIOD
        self._put_in_stm32_tx_queue(Stm32Frame(key=stm32_keys.KEY_BATTERY, data=b""))

    def _measured_level(self):
        """Level in percent, or None before the first answer of the STM32."""
        capacity = self._characteristics.get_battery_remaining_capacity()
        state = self._characteristics.get_battery_state()
        if capacity <= 0 and state == BrailleDeviceCharacteristics.BatteryState.UNKNOWN:
            return None
        return capacity
