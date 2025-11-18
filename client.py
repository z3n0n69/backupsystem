import platform 
import time 
import os 
import sys 
import shutil 


sys.setrecursionlimit(2000)

opSys = platform.system() #operating system 
isProgramrunning = True  #for while loop 

linux_startDirectory = "/home/zenon" #for linux 


toBackupDir = ["Documents", "Downloads", "Music", "Pictures", "Videos"] #directories to backup 

  


def searchFiles():
  if opSys == "Linux":
    dirlist = os.listdir(linux_startDirectory)
    print(dirlist)

    for dirForBackup in toBackupDir:
      for directory in dirlist:
        if directory == dirForBackup: 
          #get all the contents of the directory then compress it 
          print(f"[ZIPPING {linux_startDirectory}/{directory}]")
          shutil.make_archive(f"{opSys}_{directory}" , "zip" , f"{linux_startDirectory}/{directory}")
          print("[Archived]")


           
        else: 
          #if directory does not exist
          continue
          


       
  

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     
isProgramrunning = 1 

#program loop. should update the file every 30 minutes
while isProgramrunning: 
  searchFiles()
  time.sleep(900)
  print("15 minutes till archive")

