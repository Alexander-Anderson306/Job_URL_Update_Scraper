#!/opt/homebrew/anaconda3/bin/python
import requests
from bs4 import BeautifulSoup
import dbm
import time
import re
import smtplib
from email.message import EmailMessage

#append job list with links of jobs that should be compared
job_list = ["Website", "URL", "List", "Here"]

#append more search terms here
search_strings = ["apply", "apply now", "quick apply", "submit application", "start application", "i'm interested", "get started,"
"join us", "join our team", "internship", "intern", "job", "position", "opening", "vacancy"]

while True:
    link_count_dict = {}

    #go through each job link
    for job_link in job_list:
        headers = {"User-Agent": "Mozilla/5.0", "Accept-Encoding": "identity",}
        html = requests.get(job_link, headers=headers).text
        html_soup = BeautifulSoup(html, 'html.parser')

        
        #create our regular expression to search by
        pattern = re.compile(
            r"(?:%s)" % "|".join(map(re.escape, search_strings)),
            re.IGNORECASE
        )

        #count how many times the follow words appear in the html
        count = len(html_soup.find_all(string=pattern))

        #convert link to bytes for the dbm later
        byte_link = job_link.encode("utf-8")
        #append the current job link as key and count as value
        link_count_dict[byte_link] = str(count).encode("utf-8")

    #track which jobs cites have been updated
    updated_job_sites = []

    #now check the values stored in the database
    with dbm.open('jobsdb','c') as db:
        list_of_keys = list(db.keys())

        for link, count in link_count_dict.items():
            #check if this url is here
            if link in list_of_keys and count != db[link]:
                #check if the current count is not equal to the stored count
                updated_job_sites.append(link)
            
            #update count value
            db[link] = count


    #now if any of the job cites are updated send myself an email

    if len(updated_job_sites) > 0:

        #convert updated job sites to strings again
        updated_job_sites = [b.decode("utf-8") for b in updated_job_sites]

        #make email content
        email_message = "Sites Updated: "
        for job in updated_job_sites:
            email_message+= job + " "

        #NOTE: this code uses gmail. Two factor authentification with a gmail app password for this code must be created for this to work
        EMAIL = "EMAIL HERE"
        PW = "APP PASSWORD HERE"

        msg = EmailMessage()
        msg["From"] = EMAIL
        msg["To"] = EMAIL
        msg["Subject"] = "Updated Job Listings"
        msg.set_content(email_message)

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL, PW)
            smtp.send_message(msg)
        
    #wait for 24 hours
    time.sleep(86400)