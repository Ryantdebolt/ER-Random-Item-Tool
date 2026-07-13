# ER-Random-Item-Tool
A tool for people to randomly select items, bosses, and sites for playthroughs.

To run this tool, you must have an installation of Python on your device. If in doubt, most IDE can handle this part for you.

## Running in terminal
To run this in the terminal or command prompt. First, make sure that you have an up-to-date Python version available. To check this, in your command prompt type:

 - python --version

If no version of Python exists, or your version of Python is before 3, then  go to the Python download page (https://www.python.org/downloads/) and install the latest version.
We then need to make sure the "pandas" module exists for this program to run. To make sure that it exists, run the following commands and follow the prompts given to you:

 - python -m pip install --upgrade pip

 - py -m pip install pandas

With Python and Pandas installed. Use the following command in the command prompt to change to the folder of the code

  cd "insert-path-to-code-here"

If you need the path to the code, you can copy it from the file explorer and paste it after the "cd" command. Once you are in the correct folder in the command prompt, type the following command to run the code:

 - python Random_Item_Tool.py

If the code runs successfully, then you can open up the crabass.txt file to see your selected items.

## Running in IDE
To run in an IDE (such as spyder or vscode), simply hit the run button after opening the "Random_Item_Tool.py" file in the IDE.

## Run Output
When you run this tool, it will automatically generate the following:
 - Craftable
 - Remembrance
 - Armament
 - Boss
 - Ash of War
 - Spell
 - Staff/Seal
 - Emote
 - Site of Grace

## Modifying
To add or remove items from the available lists, open the corresponding .csv file in the folder and add/remove what you desire. You can open these in notepads or in a spreadsheet editor. If more sophisticated updates are desired, contact Ryan.

Have fun, gentlemen!
