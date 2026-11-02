# HIPS: Host Intrusion Prevention System

A host intrusion prevention system (HIPS) for Linux. It runs as a Django web app. Each check reads the state of the host, writes alarms to a log file, and can send an email alert.

Course project for Operating Systems 2 at Universidad Católica (UCA). Team: Carlos Troya and Alain Vega.

## What it checks

| Command | Check |
|---|---|
| 1 | Compares MD5 hashes of the files in `/bin` and of `/etc/passwd`, `/etc/group` and `/etc/shadow` with a backup copy of the hashes. |
| 2 | Lists the logged-in users (`w`). |
| 3 | Finds sniffer programs, such as `tcpdump`, on the disk and in the process list. |
| 4 | Looks for SMTP authentication failures in `/var/log/messages`. |
| 5 | Reads the mail queue (`mailq`). |
| 6 | Lists the processes that use the most CPU and memory (`ps`). |
| 7 | Finds files in `/tmp`. |
| 8 | Looks for signs of a DNS DDoS attack in a `tcpdump` capture. |
| 9 | Lists the cron jobs of each user. |
| 10 | Looks for failed login attempts. |
| 11 | Runs the initial setup. Run this command first. |
| 12 | Shows the list of commands. |

## Responses

The HIPS can respond to a threat:

- Block an IP address with `iptables`.
- Lock a user account with `passwd`.
- Stop a process with `kill -9`.
- Move a file to a quarantine directory.

The HIPS writes alarms to `/var/log/hips/alarmas.log` and responses to `/var/log/hips/prevencion.log`.

## Stack

Python, Django, Linux system tools (`iptables`, `ps`, `find`, `w`, `mailq`). Tested on CentOS.

## Run it

The checks read system files, so run the HIPS as root on a test machine.

```sh
sudo dnf install git python39 python3-pip
pip3 install django sqlalchemy sympy
git clone https://github.com/CTroya/HIPS.git
cd HIPS
python3 manage.py createsuperuser
python3 manage.py runserver
```

To send email alerts, set these environment variables before you start the server:

| Variable | Value |
|---|---|
| `HIPS_EMAIL_USER` | The Gmail address that sends the alerts. |
| `HIPS_EMAIL_PASSWORD` | A Gmail app password for that address. |
| `HIPS_ALERT_RECIPIENT` | The address that gets the alerts. |
| `DJANGO_SECRET_KEY` | A random secret key. Set it on any shared machine. |

1. Open `http://127.0.0.1:8000/login` and log in with the superuser.
2. Type `11` in the command box to run the initial setup.
3. Type `12` to see the list of commands.
