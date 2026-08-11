# PART 1: Ask the agent for the details
name = input("Enter your real name, agent: ")
gadget = input("Enter your favourite gadget: ")

# PART 2: Storing the agent data using different data types
agent_number = 7
speed_rating = 9.5
mission_count = 12
height_m = 1.65
is_active = True

# PART 3: Print each detail along with its data type
print("Name:", name, "-> type:", type(name))
print("Gadget:", gadget, "-> type:", type(gadget))
print("Agent number:", agent_number, "-> type:", type(agent_number))
print("Speed rating:", speed_rating, "-> type:", type(speed_rating))
print("Mission count:", mission_count, "-> type:", type(mission_count))
print("Height (m):", height_m, "-> type:", type(height_m))
print("Is active:", is_active, "-> type:", type(is_active))

# PART 4: Typecast the numbers and True/False value into text
agent_number_text = str(agent_number)
mission_count_text = str(mission_count)
speed_rating_text = str(speed_rating)
status_text = str(is_active)

# Verifying PART 4
print("Agent number as text:", agent_number_text, "-> type:", type(agent_number_text))
print("Mission count as text:", mission_count_text, "-> type:", type(mission_count_text))
print("Speed rating as text:", speed_rating_text, "-> type:", type(speed_rating_text))
print("Status as text:", status_text, "-> type:", type(status_text))

# PART 5: Slice the name to create a secret code name
firstthree = name[0:3]
last_letter = name[-1]
code_name = firstthree + last_letter

print("First three letters of name:", firstthree)
print("Last letter of the name:", last_letter)
print("Secret code name:", code_name)

# Reverse the gadget name using slicing
reverse_gadget = gadget[::-1]
print("Reversed gadget name:", reverse_gadget)

# Join everything together to form a secret agent badge
badge_line_1 = "Agent: " + code_name.upper()
badge_line_2 = "ID: " + agent_number_text + " | Mission " + mission_count_text
badge_line_3 = "Speed: " + speed_rating_text + " | Active " + status_text
badge_line_4 = "Secret Gadget Code: " + reverse_gadget.upper()

# Print the complete secret agent badge
print("")
print("-------------- SECRET AGENT BADGE --------------")
print(badge_line_1)
print(badge_line_2)
print(badge_line_3)
print(badge_line_4)
print("=================================================")