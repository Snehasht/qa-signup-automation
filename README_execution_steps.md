# Signup Automation - Authorized Partner

Selenium script that completes the whole signup flow on
https://authorized-partner.vercel.app/ with no manual steps, including the email OTP.

## Flow covered
1. Accept terms and conditions
2. Account setup
3. Email OTP verification (read automatically from Gmail)
4. Agency details
5. Professional experience
6. Verification and preferences (with document upload)
7. Confirm that the "My Profile" page appears

## Environment
| Item | Version |
|---|---|
| Operating system | Windows |
| Language | Python 3.13.14 |
| Framework | Selenium 4.53.0 |
| Browser | Google Chrome 159.0.8154.113 |
| Driver | ChromeDriver 159.0.8154.112 (managed automatically by Selenium) |

## Prerequisites
- Python and Google Chrome installed
- A Gmail account with 2-Step Verification turned on
- A Gmail app password: https://myaccount.google.com/apppasswords

## Setup (PowerShell)
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Create a file named `config.py` next to the script:
```python
GMAIL_ADDRESS = "yourname@gmail.com"
GMAIL_APP_PASSWORD = "your 16 letter app password"
```
`config.py` is not included in this repository because it holds private login details.

## Run
```
python signup_automation_script.py
```
On success the terminal shows `Signup completed successfully!` and `success.png` is saved.

## Test data used
| Field | Value |
|---|---|
| Name | Sneha Test |
| Email | Your Gmail with a random tag, e.g. `yourname+a1b2c3@gmail.com` (new on each run) |
| Phone | Random number starting with 98 |
| Password | @Password123 (test accounts only) |
| Agency name | Himalayan Demo Travels |
| Role | Travel Agent |
| Agency email | Random `@example.org` address |
| Website / address | example.org / Kathmandu, Nepal |
| Region of operation | Nepal |
| Students per year / success rate | 50 / 90% |
| Focus area | Undergraduate admissions to Canada |
| Services | Career Counseling, Admission Applications |
| Registration number | REG-12345 |
| Preferred country | Australia |
| Institution types | Universities, Colleges |
| Documents | Two dummy PNG files created by the script |

## AI assistance
An AI assistant (Claude) helped with parts of the script, this README and the test report layout.

## Demo Video
[Watch demo video]
(https://drive.google.com/file/d/1ar_AmGla-sdU5dr7ElWDjTraxz31Y6ZN/view?usp=sharing)
