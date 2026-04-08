import csv
import re
from pprint import pprint

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

for contact in contacts_list[1:]:
    if len(contact) >= 3:
        full_name = " ".join(contact[0:3]).split(" ")
        contact[0] = full_name[0] if len(full_name) > 0 else ""
        contact[1] = full_name[1] if len(full_name) > 1 else ""
        contact[2] = full_name[2] if len(full_name) > 2 else ""

phone_pattern = r"(\+7|8)[\s\(]?(\d{3})[\)\s-]?(\d{3})[-\s]?(\d{2})[-\s]?(\d{2})"
ext_pattern = r"доб\.?\s*(\d+)"

for contact in contacts_list[1:]:
    if len(contact) > 5:
        phone = contact[5]
        extension = ""
        ext_match = re.search(ext_pattern, phone, re.IGNORECASE)
        if ext_match:
            extension = f" доб.{ext_match.group(1)}"
        
        contact[5] = re.sub(phone_pattern, r"+7(\2)\3-\4-\5", phone) + extension

contacts_dict = {}
phone_to_key = {}  

def normalize_phone(phone):
    """Приводит телефон к виду только цифр для сравнения"""
    return re.sub(r'\D', '', phone)

for contact in contacts_list[1:]:
    if len(contact) < 2: 
        continue
    
    lastname = contact[0]
    firstname = contact[1]
    phone = contact[5] if len(contact) > 5 else ""
    
    
    found_key = None    
    
    if phone:
        norm_phone = normalize_phone(phone)
        if norm_phone in phone_to_key:
            found_key = phone_to_key[norm_phone]
    
    
    if not found_key:
        for key in contacts_dict.keys():
            dict_lastname, dict_firstname = key
            
            
            if lastname == dict_lastname:
                
                is_same_person = False
                
                
                if firstname == dict_firstname:
                    is_same_person = True
                
                
                elif len(firstname) <= 2 and dict_firstname.startswith(firstname.replace('.', '')):
                    is_same_person = True
                    
                
                elif len(dict_firstname) <= 2 and firstname.startswith(dict_firstname.replace('.', '')):
                    is_same_person = True
                
                if is_same_person:
                    found_key = key
                    break
    
    if found_key:
       
        existing_contact = contacts_dict[found_key]
        for i in range(len(contact)):
            if i < len(existing_contact) and i < len(contact):
                
                if not existing_contact[i] and contact[i]:
                    existing_contact[i] = contact[i]
        
        
        if phone:
            norm_phone = normalize_phone(phone)
            if norm_phone not in phone_to_key:
                phone_to_key[norm_phone] = found_key
    else:
        
        new_key = (lastname, firstname)        
        contacts_dict[new_key] = contact
        
        
        if phone:
            norm_phone = normalize_phone(phone)
            phone_to_key[norm_phone] = new_key


contacts_list = [contacts_list[0]] + list(contacts_dict.values())

with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(contacts_list)

pprint(contacts_list) 