import random
import sys
import requests
from bs4 import BeautifulSoup
import re
import json
import time


err = False
teacherN = 0
n = 1
k = 0
school = 1
people = []
totalTeacher = 0

RESET = "\033[0m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
CYAN = "\033[36m"
BOLD = "\033[1m"

def safe_search(pattern, text, default="N/A"):
    match = re.search(pattern, text)
    return match.group(1).strip() if match else default

def exit_saver():
    with open('database.json', 'w', encoding='utf-8') as file:
        json.dump(people, file, ensure_ascii=False)
        sys.exit("Exit successful.")

def status_checker(getter):
    if getter.status_code == 200:
        return getter.text, False
    else:
        return None, True
def main(link, school):
    global err, teacherN
    time.sleep(random.uniform(1.5, 3.0))
    headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
    getter = session.get(link,headers=headers)
    getter, err = status_checker(getter)
    if err:
        return 1
    soup = BeautifulSoup(getter, "html.parser") # type: ignore
    for k in range(9):
        for p in soup.find_all("div", class_="description", id=f"description{k}"):
            text = p.get_text().strip()
            if not text:
                continue
            try:
                teacherN = teacherN + 1
                name = text.splitlines()[0].strip()
                if not name:
                    break
                subject = safe_search(r"Fənn:(.*)", text)
                job = safe_search(r"Vəzifə:(.*)", text)
                education = safe_search(r"Bitirdiyi təhsil müəssisəsi:(.*)", text)
                people.append({'school_id' : school, 
                               'name' : name, 
                               'subject' : subject, 
                               'job' : job, 
                               'education' : education})
            except KeyboardInterrupt:
                exit_saver()
            except Exception:
                continue
            
with requests.Session() as session:
    for school in range(1, 351):
        try:
            teacherN = 0
            for n in range(1, 20):
                link = f"https://bakimektebleri.edu.az/{school}/az/teachers/{n}"
                main(link, school)
                if err == True:
                    err = False
                    break
            totalTeacher += teacherN
            print(f"Done school number #{RED}{school}{RESET}. With {YELLOW}{teacherN}{RESET} teachers.\nTotal teacher number: {GREEN}{totalTeacher}{RESET}.\n")
        except KeyboardInterrupt:
            exit_saver()

exit_saver()

