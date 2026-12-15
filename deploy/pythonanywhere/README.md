# PythonAnywhere Deployment

Expect this to take up to 50 CPU seconds.

## Initialize Web App

Create app if one doesn't exist, as manual configuration

Go to PythonAnywhere app page and set:

Source Code (Optional):

`~/Multiplex64` (Should expand to `/home/<user>/Multiplex64`)

Working Directory:

`~/Multiplex64` (Should expand to `/home/<user>/Multiplex64`)

Virtualenv (Doesn't need to exist yet):

`.venv` (Should expand to `/home/<user>/-virtualenvs/.venv`)

Static files:

`/static/` ===== `/users/<username>/Multiplex64/_staticfiles/`

## Reccomended Practices Before Taking Down Site

Create contents of .env file in advance, to copy and paste later

Have install.sh ready to be inserted into files

### Next Parts Break Existing Site!

## Clear Existing Files

Bash Terminal

```
pip freeze --user | xargs pip uninstall -y
rm -rf ~/*
rm -rf ~/.*
rm -rf /tmp/*
```

Open new console to regenerate files

## Deploy

Copy contents of [install.sh](install.sh) to `~/install.sh`

Bash Terminal

```
./install.sh
```

When prompted:

Set variables in `.env`

Finish install.sh task to complete. The site should be running.

## To Update:

Bash Terminal at `~/Multiplex64/`

```
./scripts/update.sh
```

Restart the web app
