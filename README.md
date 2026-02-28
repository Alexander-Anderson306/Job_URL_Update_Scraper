# How it works:

This scraper takes a list of job application site urls to scrape. We use beautifle soup to surch through the html of each website in the list. We count the total number of search terms from the search string list as count. We save the website url and word count as a key value pair. Every 24 hours we count the search terms again. If the number of search terms has changed then a job listing may have been added or removed from the webiste and an email is sent to the user (you)!

# How to run it:

## Python:

This code uses anaconda3 as the run time environment. To learn more about anaconda click [here](https://www.anaconda.com/download).
Anaconda3 is by no means necissary for this code, so long as you run this code in a python environment which has access to the following packages
this code will work fine.

Packages used:
- request
- bs4
- time
- re
- smtplib
- email.message


## Gmail:

This code requires the email used to be a gmail account. Additionally you must activate two factor authentification and generate an *App Password* for this script.
Click [here](https://support.google.com/accounts/answer/185839?hl=en&co=GENIE.Platform%3DDesktop) for more about gmail two factor authentification and click [here](https://support.google.com/mail/answer/185833?hl=en) for more info on making an app password.

# What to change:

Add shebang path to anaconda3 or remove the shebang: `#!/opt/homebrew/anaconda3/bin/python`

Add your job urls of interest to this list: `job_list = ["Website", "URL", "List", "Here"]` *on line 11*

Add or remove search terms of interest to this list: `search_strings = ["apply", "apply now", "quick apply", "submit application", "start application", "i'm interested", "get started,"
"join us", "join our team", "internship", "intern", "job", "position", "opening", "vacancy"]` *on line 14*

Add reciever email and email app password here:
```python
EMAIL = "EMAIL HERE"
PW = "APP PASSWORD HERE"
```
*on lines 71 and 72*
