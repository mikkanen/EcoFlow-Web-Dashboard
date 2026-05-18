#!/bin/bash
rsync -avz --exclude 'build/' --exclude '.git/' ~/Development/EcoFlow-Web-Dashboard/ mikkanen@192.168.1.32:/share/Docker/EcoFlow-Web-Dashboard/
# ssh mikkanen@Raspberry5.local "cd ~/Development/EcoFlow-Web-Dashboard/build && make -j$(nproc)"
