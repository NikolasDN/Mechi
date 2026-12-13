# Start mechi

```
ssh pi@mechi
(enter PW)
cd Mechi/RobotV3
export MECHI_CONTROL_TOKEN="$(openssl rand -hex 32)"
python3 app.py
```

Connect your phone to the same trusted network. Open
`http://mechi/?token=<the value of MECHI_CONTROL_TOKEN>`, replacing the placeholder
with the token printed with `echo "$MECHI_CONTROL_TOKEN"`.