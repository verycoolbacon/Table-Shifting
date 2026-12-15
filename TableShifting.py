debug_mode = False
continue_var = True

# imports
import secrets
import string
from sys import exit

# tables and lists
character_table = list(string.ascii_letters + string.digits + " .,:;!@#$%^&*()_+?=-/|\\")

# functions
def debug_mode_check(msg):
    global debug_mode
    if msg == "DEBUG_TEST_000":
        debug_mode = True
        print("[DEBUG ENABLED]")
        return msg
    else:
        debug_mode = False
        return msg

def encrypt(msg):
    # shuffing table
    global shuffled_table
    secrets.SystemRandom().shuffle(character_table)
    shuffled_table = "".join(character_table)
    # variables
    global encrypter_input
    global encrypter_OG_pos
    global encrypter_shift_key
    global encrypter_encrypted_pos
    encrypter_OG_pos  = []
    encrypter_shift_key = []
    encrypter_temp_key = []
    encrypter_encrypted_pos = []
    encrypter_output = []

    # debug mode and shifts
    encrypter_input = msg
    for encrypter_character in encrypter_input:
        encrypter_OG_pos.append(shuffled_table.index(encrypter_character))
        encrypter_shift_key.append(secrets.randbelow(len(shuffled_table)))
    if debug_mode:
        print(f"[DEBUG] OG pos: {encrypter_OG_pos}")
        print(f"[DEBUG] shift key temp: {encrypter_shift_key}")

    # key generator
    for encrypter_index in range(len(encrypter_input)):
        encrypter_encrypted_pos.append((encrypter_OG_pos[encrypter_index] + encrypter_shift_key[encrypter_index]) % len(shuffled_table))

    # formatting shift_key
    for encrypter_num in encrypter_shift_key:
        encrypter_temp_key.append(f"{encrypter_num:02d}")
    encrypter_shift_key = "".join(encrypter_temp_key)
    if debug_mode:
        print(f"[DEBUG] encrypted msg pos: {encrypter_encrypted_pos}")
        print(f"[DEBUG] table len: {len(shuffled_table)}")
    for encrypter_pos in encrypter_encrypted_pos:
        encrypter_output.append(shuffled_table[encrypter_pos])
    encrypter_output = "".join(encrypter_output)
    return encrypter_output, encrypter_shift_key

def decrypt(decrypter_msg,decrypter_key,decrypter_table):
    if debug_mode:
        decrypter_msg =  "_T|X-0)x?|"
        decrypter_key = "15096832602182152362"
        decrypter_table = "Kbl.ofwe&|cF?/C*#9MR0(x^6gmS5y:tV_d7IvjAUkiXL\\,h+zBW34D%Y8G2pE$!-O;ZPQ1@qsNJnu=H)aTr"
    decrypter_msg_pos = []
    decrypter_formatted_key = []
    decrypter_OG_pos = []
    decrypter_OG_msg = ""
    # getting msg pos
    try:
        for decrypter_char in decrypter_msg:
            decrypter_msg_pos.append(decrypter_table.index(decrypter_char))
    except ValueError:
        print("\nmessage charater not found in table")
        return False,"ValueError"

    # formatting key
    for decrypter_i in range(0,len(decrypter_key),2):
        decrypter_formatted_key.append(decrypter_key[decrypter_i:decrypter_i+2])

# seeing if user inputted nonsense
    try:
    # getting OG pos
        for decrypter_pos in range(len(decrypter_msg)):
            decrypter_OG_pos.append((int(decrypter_msg_pos[decrypter_pos]) - int(decrypter_formatted_key[decrypter_pos])) % len(decrypter_table))
    except IndexError:
        print("\nPlease check message and key length")
        return False,"IndexError"
    except ValueError:
        print("\nKeys should be numbers")
        return False,"ValueError"
    
    # reconstruct OG msg
    for decrypter_pos in decrypter_OG_pos:
        decrypter_OG_msg += decrypter_table[decrypter_pos]

    # debug mode output
    if debug_mode:
        print(f"[DEBUG] decrypt msg pos: {decrypter_msg_pos}")
        print(f"[DEBUG] decrypt formatted key: {decrypter_formatted_key}")
        print(f"[DEBUG] decrypt OG pos: {decrypter_OG_pos}")
        print(f"[DEBUG] decrypt OG msg: {decrypter_OG_msg}")
    return True,decrypter_OG_msg

def salt_func(msg):
    # coming soon
    # salt_str = ""
    # result = ""
    # salt_len = secrets.randbelow(len(msg))
    # for times in range(salt_len):
    #     salt_str += secrets.choice(shuffled_table)
    # result = msg + "~" + salt_str
    # if debug_mode:
    #     print(F"[DEBUG] salt len: {salt_len}")
    #     print(f"[DEBUG] salted result: {result}")
    # return result
    return msg

# functions end

# main script

while continue_var == True:
    mode_choice = input("E for encrytper\nD for decrypter\nQ to quit\ninput here: ")
    if mode_choice.upper() == "E":
        encrypter_encrypted_msg, encrypter_key = encrypt(debug_mode_check(input("input for encrypter: ")))
        salted_encrypted_msg = salt_func(encrypter_encrypted_msg)

        # self test
        decrypter_status,self_test_result = decrypt(encrypter_encrypted_msg,encrypter_key,shuffled_table)
        if not debug_mode:
            if self_test_result != encrypter_input:
                print(f"\ndecrypter run status: {decrypter_status}")
                print(f"self test result: {self_test_result}")
                print(f"input: {encrypter_input}")
                print(f"key: {encrypter_key}")
                raise RuntimeError("[SELF TEST FAILED]")
            
        # outputting
        print(f"\nOG msg: {encrypter_input}")
        print(f"encrypted msg: {salted_encrypted_msg}")
        print(f"key: {encrypter_key}")
        print(f"table: {shuffled_table}\n")
        print("MAKE SURE TO KEEP ALL INFOMATIONS")

        # continue func
        continue_choice = input("\ncontinue? [y/n] ")
        while True:
            if continue_choice.upper() == "Y":
                break
            elif continue_choice.upper() == "N":
                mode_choice = ""
                continue_var = False
                break
            else:
                print("Please enter Y or N")
                continue_choice = input("enter again [y/n]: ")

    elif mode_choice.upper() == "D":
        while True:
            decrypter_input_msg = debug_mode_check(input("input msg: "))
            if debug_mode:
                decrypter_status,decrypter_decrypted_msg = decrypt("","","")
                break
            decrypter_input_key = input("input key: ")
            decrypter_input_table = input("input table: ")
            decrypter_status,decrypter_decrypted_msg = decrypt(decrypter_input_msg,decrypter_input_key,decrypter_input_table)
            # seeing if the user inputted nonsense
            if decrypter_status == True:
                break
            if decrypter_status == False:
                print(f"decrypter run status: {decrypter_status}")
                print(f"error type: {decrypter_decrypted_msg}")
        print(f"decrypted msg: {decrypter_decrypted_msg}")

        # continue func
        continue_choice = input("\ncontinue? [y/n] ")
        while True:
            if continue_choice.upper() == "Y":
                break
            elif continue_choice.upper() == "N":
                mode_choice = ""
                continue_var = False
                break
            else:
                print("\nPlease enter Y or N")
                continue_choice = input("enter again [y/n]: ")
    # quitting here
    elif mode_choice.upper() == "Q":
        exit()
    else:
        print("\nPlease enter Q/E/D")
        continue
