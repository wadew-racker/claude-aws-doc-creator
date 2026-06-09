#!/bin/bash

# Validate parameter
if [ $# -ne 1 ]; then
    echo "Usage: $0 <backup-directory-name>"
    exit 1
fi

BACKUP_NAME="$1"

# Validate directory name (no spaces, valid for Linux/Windows/macOS)
if [[ "$BACKUP_NAME" =~ [[:space:]] ]] || [[ ! "$BACKUP_NAME" =~ ^[a-zA-Z0-9._-]+$ ]]; then
    echo "Error: Directory name must not contain spaces or special characters"
    exit 1
fi

# Get project directory and parent directory
PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
PARENT_DIR="$(dirname "$PROJECT_DIR")"
BACKUP_DIR="$PARENT_DIR/$BACKUP_NAME"

# Create backup directory
if [ -d "$BACKUP_DIR" ]; then
    echo "Error: Directory '$BACKUP_NAME' already exists in parent folder"
    exit 1
fi

mkdir -p "$BACKUP_DIR"

# Copy files excluding git-related files
rsync -a --exclude='.git/' --exclude='.gitignore' --exclude='.gitattributes' --exclude='.gitmodules' "$PROJECT_DIR/" "$BACKUP_DIR/"

echo "Backup created successfully at: $BACKUP_DIR"
