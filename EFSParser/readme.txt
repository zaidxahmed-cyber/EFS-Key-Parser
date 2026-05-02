--PREREQUISITES--

1.openssl
2.windows defender or any other antivirus must be off
3.sleuthkit
4.Powershell scripts must be allowed to run
5.For Part A, must export the clusters assigned to the encrypted file as sleuth kit has a limitation that it only exports the encrypted data but we need the entire cluster/clusters assigned to it.
6.No need to install mimikatz its already provided in the zip file. Try not to change the directories of the files.
7. For Static Acquisition, you need a forensic image.
8.7Zip
9.Python
10. psutil library
11. pycryptodome




--HOW TO RUN--

1.Make sure to disable windows defender/antivirus
2.Run the EFSParser.exe
3.There will be two options Live or Static Acquisition, Choose Whatever you like.
