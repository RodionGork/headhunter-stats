from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
import re
import sys
import time

numre = re.compile('^\D+(\d+).*')

skills = {
    'java': r'java\b',
    'go': r'(?:\bgo\b)|golang',
    'cpp': r'[cс]\+\+|\bqt\b',
    'cs': r'[cс]\#|\bnet\b',
    '1c': r'\b1\s?[cс]\b',
    'py': 'python|django',
    'php': 'php',
    'rust': 'rust',
    'ruby': 'ruby|rails',
    'bitrix': 'bitrix|битрикс',
    'scada': r'scada|\bplcb|\bплк\b',
    'swift': r'\bios\b|swift',
    'erlang': 'erlang|elixir|phoenix',
    'scala': 'scala',
    'kotlin': 'kotlin',
    'android': 'android|андроид',
    'js': r'javascript|\bnode(?:js)?\b|react|angular|\bjs\b'
}

vaccount = {}
compskills = {}
vacseen = set()

areas = {'msk': 1, 'spb': 2, 'ekb': 3, 'nsk': 4, 'kzn': 88}
area = areas[sys.argv[1]] if len(sys.argv) > 1 else 2
excltext = 'excluded_text=менеджер%2Cаналитик%2Cqa%2Cmanager'

driver = webdriver.Chrome('./chromedriver')
page = 0
dupes = 0
while True:
    driver.get("https://hh.ru/search/vacancy?text=программист&items_on_page=100&%s&area=%s&page=%s" % (excltext, area, page))
    retries = 0
    while retries < 5:
        vacs = driver.find_elements(By.CSS_SELECTOR, '[data-qa=vacancy-serp__vacancy]')
        if len(vacs) == 0:
            break
        if len(vacs) == 100:
            break
        driver.execute_script('arguments[0].scrollIntoView()', vacs[-1])
        retries += 1
        time.sleep(1)
    if len(vacs) == 0:
        break
    page += 1
    print('# page %s (%s)' % (page, len(vacs)))
    for v in vacs:
        title = v.find_element(By.CSS_SELECTOR, '[data-qa=serp-item__title-text]')
        link = title.find_element(By.XPATH, '../../..').get_attribute('href')
        vac = numre.match(link).group(1)
        if vac in vacseen:
            print('# duplicate vacancy', vac)
            dupes += 1
            continue
        vacseen.add(vac)
        emp = v.find_elements(By.CSS_SELECTOR, '[data-qa=vacancy-serp__vacancy-employer]')
        empcode = numre.match(emp[0].get_attribute('href')).group(1) if len(emp) == 1 else '???'
        skill = []
        for s in skills:
            if re.search(skills[s], title.text, re.IGNORECASE) is not None:
                skill.append(s)
                if s not in compskills:
                    compskills[s] = set()
                compskills[s].add(empcode)
                if s not in vaccount:
                    vaccount[s] = 1
                else:
                    vaccount[s] += 1
        if len(skill) == 0:
            if re.search(r'sql', title.text, re.IGNORECASE):
                skill.append('sql')
            elif re.search(r'\bc\b|\bси\b', title.text, re.IGNORECASE):
                skill.append('c')
            else:
                skill.append('---')
        print(vac, empcode, ','.join(skill), title.text)
driver.close()
print('# positions total')
print(len(vacseen))
if dupes > 0:
    print('# duplicates skipped')
    print(dupes)
print('# position counts per language')
print(vaccount)
cscnt = {}
for s in compskills:
    cscnt[s] = len(compskills[s])
print('# companiy counts per language')
print(cscnt)
