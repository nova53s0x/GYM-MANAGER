import os

def add_member(name, last_name, phone, level):
    try:
        file_name = os.path.join("GYM_MANAGER", "data", "members_info", f"{name}_{last_name}.txt")
       
        with open(file_name, "w") as member:
            member.write(f"Name = {name}\n")
            member.write(f"Last Name = {last_name}\n")
            member.write(f"Number Phone = {phone}\n")
            member.write(f"Level = {level}")


    except Exception as e:
        print(f"Error in add mamber _ {e}")


def show_members():
    file_path = os.path.join("GYM_MANAGER", "data", "members_info")
    member_file = os.listdir(file_path)
    member = [os.path.splitext(f)[0] for f in member_file if f.endswith(".txt")]
    return member

def add_achievements(achievements, name):

    path = os.path.join("GYM_MANAGER", "data", "member_achievements", f"{name}.txt")

    try:
        with open(path, "a") as achievement :
            achievement.write(f"{achievements}\n")

    except Exception as e:
        print(f"Error in add achievements _ {e}")


def remain(date, amount, name):

    path = os.path.join("GYM_MANAGER", "data", "tuitions", f"{name}.txt")

    try:
        with open(path,"a") as tuitions :
            tuitions.write(f"{date}\n{amount}\n\n")

    except Exception as e:
        print(f"Error in add tuitions _ {e}")


def show_remained():
    file_path = os.path.join("GYM_MANAGER", "data", "tuitions")
    member_file = os.listdir(file_path)
    member = [os.path.splitext(f)[0] for f in member_file if f.endswith(".txt")]
    return member
