#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import smtplib
import ssl
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from Security.Mail import sender, smtpserver, smtpusername, smtppassword, smtpport

########################################
# declaration of default mail settings #
########################################
###
#
# Provide the following values
# sender = <Email Adresse Sender>
# smtpserver = <FQDN des SMTP Servers>
# smtpport = <SMTP Port> z.B.: 25, 465, 578
# smtpusername = <Username für SMTP Authentication>
# smtppassword = <Passwort für SMTP Authentication>

# use TLS encryption for the connection


########################################
# function to send a mail              #
########################################
def sendmail(
    recipient,
    subject,
    content,
    sender=sender,
    smtpserver=smtpserver,
    smtpusername=smtpusername,
    smtppassword=smtppassword,
    smtpport=smtpport,
    usetls=True,
    usessl=False,
    multipart="alternative",
    multicontent=["plain", "html"],
    filename="noname.pdf"
):

    # generate a RFC 2822 message
    # 	msg = MIMEText(content)
    msg = MIMEMultipart(multipart)
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject

    part1 = MIMEText(content[0], multicontent[0])
    if multicontent[1] == "html":
        part2 = MIMEText(content[1], multicontent[1])
    elif multicontent[1] == "pdf":
        part2 = MIMEApplication(content[1], _subtype=multicontent[1])
        part2.add_header('content-disposition', 'attachment',
                         filename=filename)
    msg.attach(part1)
    msg.attach(part2)

    # open SMTP connection
    if usessl:
        context = ssl.create_default_context()
        context.set_ciphers("DEFAULT:!TLSv1.2")
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        server = smtplib.SMTP_SSL(smtpserver, smtpport, context=context)
    else:
        # context = ssl.SSLContext(ssl.PROTOCOL_TLS)
        server = smtplib.SMTP_SSL(smtpserver, smtpport)

    # start TLS encryption
    if usetls:
        context = ssl.create_default_context()
        server = smtplib.SMTP_SSL(smtpserver, smtpport, context=context)
        server.starttls()

    # login with specified account
    if smtpusername and smtppassword:
        server.login(smtpusername, smtppassword)

    # send generated message
    server.sendmail(sender, recipient, msg.as_string())

    # close SMTP connection
    server.quit()
