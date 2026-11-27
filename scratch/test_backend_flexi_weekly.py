# -*- coding: utf-8 -*-
import json
import requests
import sys

# Let's inspect what backend returns when POSTing to /worktemplates/flexi with totalWorkDurationInMinutes: 0
# vs totalWorkDurationInMinutes: 10080
# First let's get auth token from sp.dev.zoolwork.com or check if we can simulate it
print("Checking backend behavior for Flexible Weekly template...")
