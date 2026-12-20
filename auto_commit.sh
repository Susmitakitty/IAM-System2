#!/bin/bash

echo "Pulling latest changes..."

git pull --rebase origin main || exit 1

echo "Running analyzer..."

python data_analyzer.py || exit 1

echo "Generating PDF report..."

python generate_report.py || exit 1

echo "Adding files..."

git add .

echo "Enter commit message:"
read msg

if [ -z "$msg" ]; then
    echo "Commit message cannot be empty."
    exit 1
fi

git commit -m "$msg" || exit 1

git push origin "$(git branch --show-current)"

echo "Changes pushed successfully."