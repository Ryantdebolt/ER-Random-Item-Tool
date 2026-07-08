# Elden Ring race where we must acquire 9 random things.
# Those things are Craftable, Remembrance, Armament, Boss, Ash of War, Spell,
# Staff/Seal, Emote, and Site of Grace.

# Import modules needed to complete opperations
# Note code will not work without these imports
import pandas as pd
import random

# Initialize lists
craftables = []
rememberances = []
armaments = []
bosses = []
aows = []
spells = []
spellTypes = []
stavesSeals =[]
catalyst = []
emotes = []
sites = []

# Read the craftables
df = pd.read_csv('Craftables.csv')
for index, row in df.iterrows():
    craftables.append(row["Craftables"])

# Read the rememberances
df = pd.read_csv('Rememberances.csv')
for index, row in df.iterrows():
    rememberances.append(row["Rememberances"])

# Read the rememberances
df = pd.read_csv('Armaments.csv')
for index, row in df.iterrows():
    armaments.append(row["Armaments"])

# Read the Boss
df = pd.read_csv('Bosses.csv')
for index, row in df.iterrows():
    bosses.append(row["Bosses"])

# Read the AOW
df = pd.read_csv('AOWS.csv')
for index, row in df.iterrows():
    aows.append(row["AOWS"])

# Read the Spell
df = pd.read_csv('Spells.csv')
for index, row in df.iterrows():
    spells.append(row[["Spells", "Type"]])
    
# Read the Catalyst
df = pd.read_csv('StavesSeals.csv')
for index, row in df.iterrows():
    stavesSeals.append(row[["Catalysts", "Type"]])

# Read the Emote
df = pd.read_csv('Emotes.csv')
for index, row in df.iterrows():
    emotes.append(row["Emotes"])

# Read the Site of Grace
df = pd.read_csv('SitesOfGrace.csv')
for index, row in df.iterrows():
    sites.append(row["Sites of Grace"])
    
# Select the Items to be used
craftable = random.choice(craftables)
remembrance = random.choice(rememberances)
armament = random.choice(armaments)
boss = random.choice(bosses)
aow = random.choice(aows)
spell = random.choice(spells)
emote = random.choice(emotes)
site =random.choice(sites)

# Filter catalysts based on chosen spell
if spell.Type == "Sorcery":
    stavesSeals = [c for c in stavesSeals if c.Type == "Staff"]
else:
    stavesSeals = [c for c in stavesSeals if c.Type == "Seal"]   
catalyst = random.choice(stavesSeals)

# Save to file for ease of sharing
with open("crabass.txt", 'w') as txt:
    txt.write(f"Craftable:     {craftable}\n")
    txt.write(f"Remembrance:   {remembrance}\n")
    txt.write(f"Armament:      {armament}\n")
    txt.write(f"Boss:          {boss}\n")
    txt.write(f"Ash of War:    {aow}\n")
    txt.write(f"Spell:         {spell.Spells}\n")
    txt.write(f"Staff/Seal:    {catalyst.Catalysts}\n")
    txt.write(f"Emote:         {emote}\n")
    txt.write(f"Site of Grace: {site}\n")
    txt.close
