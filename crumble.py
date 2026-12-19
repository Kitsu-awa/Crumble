import socket
import sys
import os
import subprocess
import time    
lastscan = 0
books=[]
audiobooks=[]
import random
aliasargs=[]
server = "127.0.0.1"       #settings
chans = ["#testing"]
indexedserver="test.com"
botnick = "crumble"
loc="/opt/ircbot/"
names={}
tell={}
onjoin={}
rec=0
recfile=""
recname=""
recd=[]
irc = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #defines the socket
print("connecting to:"+server)
irc.connect((server, 6667))                                                         #connects to the server
def ircsend(msg):
 print("sending|",msg)
 irc.send(msg.encode('utf-8'))
ircsend("USER "+ botnick +" "+ botnick +" "+ botnick +" :Request books from me\n") #user authentication
ircsend("NICK "+ botnick +"\n")                            #sets nick
ircsend("PRIVMSG nickserv :iNOOPE\r\n")   #auth
text=irc.recv(4040).decode("utf-8", errors='ignore')
print(text)
def listdir(a):
 b=[]
 c=os.listdir(a)
 for x in c:
  b.append(x)
  if os.path.isdir(a+"\\"+x):
   d=listdir(a+"\\"+x)
   for y in d:
    b.append(x+"\\"+y)
 return b
for x in chans:ircsend("JOIN "+ x +"\n")
while 1:    #puts it in a loop
  raw=irc.recv(2040).decode("utf-8", errors='ignore')  #receive the text
  raw=raw.split("\n")
  for text in raw:
   name="NoName"
   if text.find("!")!=-1 and text[0]==":":
     name=text[1:text.find("!")]
     print("name",name)
     if name in names:
      names[name]+=1
     else:names[name]=0
   print(text)   #print text to console
   if text.find("End of /MOTD command.")!=-1:
      for x in chans:ircsend("JOIN "+ x +"\n")
   if text.find("PRIVMSG #")!=-1: #handle commands
      command=text[text.find("PRIVMSG"):999]
      chan=command[command.find("#"):999]
      chan=chan[0:chan.find(":")-1].strip()
      print("|"+chan+"|")
      command=command[command.find(":")+1:999]
      out=""
      longout=[]
      if command.startswith(":help"):longout=[":audiofind finds audiobooks",":bookfind finds books",":help for help,this will be true for most bots in this server"]
      if command.startswith(":bookfind "):
       command=command[10:999].strip().lower()
       print("."+command+".")
       print("finding")
       if int(time.time())-lastscan>60*20:
        a=listdir("Z:\\books")
        lastscan = int(time.time())
        books=[]
        for x in a:books.append(x.lower())
        a=[]
       for x in books:
        if x.find(command)!=-1:
         print(x)
         longout.append(indexedserver+"/ftp/books/"+x.replace("\\","/"))
      if command.startswith(":audiofind "):
       command=command[11:999].strip().lower()
       print("."+command+".")
       print("finding")
       if int(time.time())-lastscan>60*20:
        a=listdir("Z:\\audiobooks")
        lastscan = int(time.time())
        audiobooks=[]
        for x in a:audiobooks.append(x.lower())
        a=[]
       for x in audiobooks:
        if x.find(command)!=-1:
         print(x)
         longout.append(indexedserver+"/ftp/books/"+x.replace("\\","/"))
      if out!="":ircsend("PRIVMSG "+chan+" :"+ out+"\n")
      if longout!=[]:
       y=0
       for x in longout:
        y+=1
        ircsend("PRIVMSG "+name+" :"+x+"\n")
        if y>40:
         y=0
         break
   if text.find("PRIVMSG "+botnick+" :") !=-1: #allow for direct control of bot
     ircsend(text.split("PRIVMSG "+botnick+" :")[1]+"\n")        #join the chan
   if text.find('PING') != -1:                          #check if 'PING' is found
      ircsend('PONG ' + text.split() [1] + '\r\n') #returnes 'PONG' back to the server (prevents pinging out!
