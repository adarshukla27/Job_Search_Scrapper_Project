from bs4 import BeautifulSoup
import requests
from datetime import datetime, timedelta

def parse_posted_on(posted_text):
    # Example: 'Posted few days ago', 'Posted today', 'Posted 2 days ago'
    posted_text = posted_text.lower()
    if 'today' in posted_text:
        return datetime.now()
    elif 'few' in posted_text:
        return datetime.now()
    elif 'day' in posted_text:
        days = [int(s) for s in posted_text.split() if s.isdigit()]
        if days:
            return datetime.now() - timedelta(days=days[0])
    return datetime.min  # fallback for unknown formats

def job_search(search_item):
    response = requests.get(
        f'https://www.timesjobs.com/candidate/job-search.html?searchType=personalizedSearch&from=submit&searchTextSrc=&searchTextText=&txtKeywords={search_item}&txtLocation=',
        headers={'User-Agent': 'Mozilla/5.0'}
    ).text
    soup = BeautifulSoup(response, 'html.parser')
    jobs = soup.find_all('li', class_='clearfix job-bx wht-shd-bx')

    job_list = []
    for job in jobs:
        job_title = job.find('h2', class_='heading-trun').text.replace(' ', '').strip()
        company_name = job.find('h3', class_='joblist-comp-name').text.strip()
        posted_on = job.find('span', class_='sim-posted').text.strip()
        skill_set = job.find('div', class_='more-skills-sections').text.replace(' ', '').split()
        location = job.find('li', class_='srp-zindex location-tru').text.strip()
        more_info = job.header.a['href']
        posted_date = parse_posted_on(posted_on)
        job_list.append({
            'job_title': job_title,
            'company_name': company_name,
            'posted_on': posted_on,
            'posted_date': posted_date,
            'skill_set': skill_set,
            'location': location,
            'more_info': more_info
        })

    # Sort jobs by posted_date (latest first)
    job_list.sort(key=lambda x: x['posted_date'], reverse=True)

    for job in job_list[:5]:
        print(f'\nJob Title: {job["job_title"]}')
        print(f'Company Name: {job["company_name"]}')
        print(f'Posted On: {job["posted_on"]}')
        print(f'Skill Set: {job["skill_set"]}')
        print(f'Location: {job["location"]}')
        print(f'More Info: {job["more_info"]}')
        print('\n--------------------------------------------------------------------')

if __name__ == "__main__":
    search_item = input('Enter the job title or keyword to search: ')
    job_search(search_item)