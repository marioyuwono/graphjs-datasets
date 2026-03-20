@echo off
REM Check if a parameter was provided
IF "%~1"=="" (
    echo Usage: %~nx0 fullpath\filename.ext
    exit /b 1
)

REM Extract filename with extension (no folder)
set "filename=%~nx1"

REM Extract filename without extension
set "nameOnly=%~n1"

REM Extract extension only
set "extension=%~x1"
set "extension=%extension:~1%"  REM Remove the leading dot

REM Check if extension is "json"
IF /I "%extension%"=="json" (
	clean.py %~1
	call import %nameOnly%.ndjson
	del posts\%nameOnly%.ndjson
	goto out
)

REM Display results
echo Full filename: %filename%
echo Name without extension: %nameOnly%
echo Extension: %extension%

REM Check if extension is "ndjson"
IF /I "%extension%"=="ndjson" (
    ::echo The file has an NDJSON extension.
	call sanity dataset import posts\%filename% production
	if exist %nameOnly%.json del %nameOnly%.ndjson
) ELSE (
    echo The file does NOT have an NDJSON extension.
)

@REM pause

:out
