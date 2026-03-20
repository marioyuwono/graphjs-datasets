@echo off
call import %1
set d=posts6
if not exist %d% md %d%
move %1 %d%
