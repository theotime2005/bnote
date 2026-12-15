#!/bin/bash

# Function to display a formatted log message
log() {
  echo -e "\e[1;34m#########################################################################"
  echo -e "# $1"
  echo -e "##########################################################################\e[0m"
}
# Function to display a success message
success() {
  echo -e "\e[1;32m✔️  $1\e[0m"
}

# Function to display an error message and exit
error() {
  echo -e "\e[1;31m❌  $1\e[0m"
  exit 1
}

# Function to display an informational message
info() {
  echo -e "\e[1;33m🔹 $1\e[0m"
}

# Check if an argument is provided
if [ -z "$1" ]; then
  error "Usage: $0 <tar.gz-filename>"
fi

log "STEP 1: Checking the input file"
info "Detected argument: $1"

# Extract the tar file
if tar -xvf "$1"; then
  success "Successfully extracted the TAR file."
else
  error "Failed to extract the TAR file."
fi

# Retrieve the folder name (without .tar.gz extension)
log "STEP 2: Determining the extracted folder name"
folder_name=$(basename "$1" .tar.gz)
if [ -d "$folder_name" ]; then
  success "Folder found: $folder_name"
else
  error "The folder $folder_name does not exist."
fi

# Rename the extracted folder
log "STEP 3: Renaming the folder"
if mv "$folder_name" bnote; then
  success "Folder successfully renamed to 'bnote'."
else
  error "Failed to rename the folder."
fi

# Navigate into the bnote folder
log "STEP 4: Accessing the folder"
if cd bnote; then
  success "Successfully accessed the 'bnote' folder."
else
  error "Failed to access the 'bnote' folder."
fi

# Create a virtual environment and install dependencies
log "STEP 5: Creating the Python virtual environment"
if python3 -m venv venv; then
  success "Virtual environment successfully created."
else
  error "Failed to create the virtual environment."
fi

# Install dependencies using the correct filename
log "STEP 6: Installing Python dependencies using py3-none-any.whl file"
if venv/bin/pip install --no-index --find-links ~/whl ~/bnote/"$folder_name"-py3-none-any.whl; then
  success "Dependencies installed successfully."
else
  error "Failed to install dependencies."
fi

log "🎉 DEPLOYMENT COMPLETED SUCCESSFULLY!"
