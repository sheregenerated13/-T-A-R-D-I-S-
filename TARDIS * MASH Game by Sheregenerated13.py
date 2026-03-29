import random

print("* T * A * R * D * I * S *\n")
print("This game is in the style of MASH, but with Doctor Who answers. The acronym stands for Time - Associate - Regeneration - Destination - Investigation - Sayonara. Creator can be found at the social media handle @sheregenerated or @sheregenerated13. Now that's all settled... fancy a trip in the box?\n")
answer = ""
doctors = ["the First Doctor", "the Second Doctor", "the Third Doctor", "the Fourth Doctor", "the Fifth Doctor", "the Sixth Doctor", "the Seventh Doctor", "the Eighth Doctor", "the War Doctor", "the Ninth Doctor", "the Tenth Doctor", "the Eleventh Doctor", "the Twelfth Doctor", "the Thirteenth Doctor", "the Fugitive Doctor", "the Fourteenth Doctor", "the Fifteenth Doctor"]
time = ["the year 3000", "present day", "the past", "the future", "1918", "the 51st century", "same time next week"]
associate = ["K-9", "Bill", "Yaz", "Ruby", "Belinda", "Clara", "someone you just met", "Dan", "the fam", "Sarah Jane", "Rose", "Rory and Amy", "your friend", "your coworker", "a family member"]
destination = ["Earth", "Midnight", "Skaro", "Gallifrey", "an alternate universe", "another dimension", "another universe", "Aberdeen", "Satellite 5", "an orphan planet", "the lost moon of Poosh", "the Ood-Sphere", "Marinus", "New Earth", "Sontar", "Pacifico Del Rio"]
investigating = ["a murder", "a series of inexplicable events", "an anomaly", "a conspiracy", "a cataclysmic event", "the Doctor", "historical alterations", "an alien artifact", "a mysterious summons", "something strange with your life"]
sayonara = ["become stuck in an alternate universe", "sacrifice yourself for the Doctor", "sacrifice yourself to save humanity", "leave the Doctor", "be left by the Doctor", "become a fixed point in time", "find new thing to dedicate yourself to", "stay behind on a planet to negotiate peace"]
while answer != "Let's go!":
  answer = input('Allons-y! (type "Let\'s go!" and press Enter to continue) ')
  if answer != "Let's go!":
    doctors.append(answer)

# Random selection
print("\nYour first trip is to " + random.choice(time) +
      ". You will be accompanied by " + random.choice(associate) +
      ". You will be given a TARDIS key by  " + random.choice(doctors) +
      ". You will travel to " + random.choice(destination) +
      ". You will be investigating " + random.choice(investigating) +
      ". In the end, you will " + random.choice(sayonara) + ".")