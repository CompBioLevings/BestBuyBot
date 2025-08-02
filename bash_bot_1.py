#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tues Jan 26 14:33:39 2020

This is a script to extract text from Best Buy websites looking for GTX 3060 Ti graphics cards that are back in stock.  Specifically, it extracts all text and identifies the 'Add to Cart' button (for sitest that list the text "Add to Cart" rather than something else like "Out of Stock"), adds the item to cart, and signs me in ready to checkout- and then sends an alert to the desktop.

@author: danlevings
"""

# If testing- first open a terminal and use the following two commands
# conda activate bestbuybot
# ipython

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import PySimpleGUI as sg
import os
import subprocess

os.chdir("/home/daniel/bin/BestBuyBot")

# Import Best Buy signin info
import info

# Get links for product (RTX 3060 Ti variants) to check on - load them from text file
with open('BestBuy_URLs.txt', 'r') as file:
    RTX3060TiLINK = file.read().splitlines()

# make sure this path is correct
PATH = "/home/daniel/bin/BestBuyBot/chromedriver"

# Load chromedriver in selenium with my default chrome profile
options = webdriver.ChromeOptions()
# options.add_argument(r"--user-data-dir=/home/daniel/.config/google-chrome/[profile]") #Path to your chrome profile if using custom user profile - NOT Default
driver = webdriver.Chrome(executable_path=PATH, options=options)

# Modify the value of "i" to change which site video card you are constantly checking using terminal input
i=0
driver.get(RTX3060TiLINK[i])

print(RTX3060TiLINK[i])

isComplete = False

while not isComplete:
    try:
        # find add to cart button with selenium - may need to update this regularly with Best Buy changes
        atcBtn = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.XPATH, "/html/body/div[5]/div[4]/div[2]/div/div[7]/div[1]/div"))
        )

    except:
        driver.refresh()
        continue

    print("Add to cart button found")

    try:
        # add to cart
        atcBtn.click()
        
        # Make pop-up if it becomes clickable
        # Define the window's contents
        layout = [  [sg.Text("One of the video cards was found!!!")],
                    [sg.Input()],
                    [sg.Button('Ok')] ]

        # Create the window
        window = sg.Window('Window Title', layout)
        
        # Display and interact with the Window
        event, values = window.read()
        
        # second add to cart button
        try:
            atcBtn2 = WebDriverWait(driver, 1).until(
                EC.element_to_be_clickable((By.XPATH, '//*[@id="cartApp"]/div[2]/div/div[1]/div/div[1]/div[1]/section[2]/div/div/div[3]/div/div[1]'))
            )
        except:
            continue

        # Second add to cart button click
        atcBtn2.click()

        isComplete = True

    except:
        # make sure this link is the same as the link passed to driver.get() before looping
        driver.get(RTX3060TiLINK[i])
        print("Error - restarting bot")
        continue

print("Ready to sign in and complete order!")

window.close()

# Make a pop-up window to get my attention
# Define the window's contents
layout = [  [sg.Text("Video card waiting to be purchased!!!")],
            [sg.Input()],
            [sg.Button('Ok')] ]

# Create the window
window = sg.Window('Window Title', layout)

# Display and interact with the Window
event, values = window.read()

# Do something with the information gathered
print('Awesome, moving on', values[0], "!")

# Finish up by removing from the screen
window.close()
