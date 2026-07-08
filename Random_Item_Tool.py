# Elden Ring race where we must acquire 9 random things.
# Those things are Craftable, Remembrance, Armament, Boss, Ash of War, Spell,
# Staff/Seal, Emote, and Site of grace.
import pandas as pd
import random

# Initialize lists
craftables = []
rememberances = []
armaments = []
bosses = []
aows = []
spells = []
stavesSeals =[]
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
df = pd.read_csv('AOWs.csv')
for index, row in df.iterrows():
    aows.append(row["AOWS"])

# Read the Spell
df = pd.read_csv('Spells.csv')
for index, row in df.iterrows():
    spells.append(row["Spells"])

# Read the Catalyst
df = pd.read_csv('StavesSeals.csv')
for index, row in df.iterrows():
    stavesSeals.append(row["Staves/Seals"])

# Read the Emote
df = pd.read_csv('Emotes.csv')
for index, row in df.iterrows():
    emotes.append(row["Emotes"])

# Read the Site of Grace
df = pd.read_csv('SitesOfGrace.csv')
for index, row in df.iterrows():
    sites.append(row["Sites of Grace"])

# Save to file for ease of sharing
with open("crabass.txt", 'w') as txt:
    txt.write(f"Craftable: {random.choice(craftables)}\n")
    txt.write(f"Remembrance: {random.choice(rememberances)}\n")
    txt.write(f"Armament: {random.choice(armaments)}\n")
    txt.write(f"Boss: {random.choice(bosses)}\n")
    txt.write(f"Ash of War: {random.choice(aows)}\n")
    txt.write(f"Spell: {random.choice(spells)}\n")
    txt.write(f"Staff/Seal: {random.choice(stavesSeals)}\n")
    txt.write(f"Emote: {random.choice(emotes)}\n")
    txt.write(f"Site of Grace: {random.choice(sites)}\n")
