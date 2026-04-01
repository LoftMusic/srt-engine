# Text2PAD Documentation

> Text-based syntax for PAD (Process Automation Documentation) actions

This format is used for webscraping and automation tasks that can't be handled by Playwright/Puppeteer visual workflows.

---

## Overview

Text2PAD provides a plain-text way to describe browser actions, navigation, data extraction, and form submissions.

---

## Variables\DataTable Actions

### CreateNewDatatable
Creates a new empty data table.

```
Variables.CreateNewDatatable
InputTable: { }
DataTable=> DataTable
```

### AddRowToDataTable.AppendRowToDataTable
Adds a row to an existing data table.

```
Variables.AddRowToDataTable.AppendRowToDataTable
DataTable: ``
RowToAdd: ``
```

### DeleteRowFromDataTable
Deletes a row at a specific index.

```
Variables.DeleteRowFromDataTable
DataTable: ``
RowIndex: ``
```

### ModifyDataTableItem
Modifies a specific cell value.

```
Variables.ModifyDataTableItem
DataTable: ``
ColumnNameOrIndex: ``
RowIndex: ``
Value: ``
```

### FindOrReplaceInDataTable.FindItemInDataTableEverywhere
Searches for a value in the entire data table.

```
Variables.FindOrReplaceInDataTable.FindItemInDataTableEverywhere
DataTable: ``
AllMatches: True
ValueToFind: ``
MatchCase: False
MatchEntireCellContents: False
DataTableMatches=> DataTableMatches
```

### AddColumnToDataTable.AppendColumnToDataTable
Adds a new column to a data table.

```
Variables.AddColumnToDataTable.AppendColumnToDataTable
DataTable: ``
ColumnName: ``
```

### DeleteColumnFromDataTable.DeleteColumnWithName
Deletes a column by name.

```
Variables.DeleteColumnFromDataTable.DeleteColumnWithName
DataTable: ``
ColumnName: ``
```

### DeleteEmptyRowsFromDataTable
Removes rows containing empty values.

```
Variables.DeleteEmptyRowsFromDataTable
DataTable: ``
```

### DeleteDuplicateRowsFromDataTable
Removes duplicate rows.

```
Variables.DeleteDuplicateRowsFromDataTable
DataTable: ``
```

### ClearDataTable
Clears all data from a data table.

```
Variables.ClearDataTable
DataTable: ``
```

### SortDataTable.SortWithColumnName
Sorts data table by column name.

```
Variables.SortDataTable.SortWithColumnName
DataTable: ``
ColumnName: ``
Order: Variables.SortDirection.Ascending
```

### FilterDataTable
Filters data table based on parameters.

```
Variables.FilterDataTable
DataTable: ``
FilterParameters: ``
MatchCase: True
FilteredDataTable=> FilteredDataTable
```

### MergeDataTables
Merges two data tables.

```
Variables.MergeDataTables
FirstDataTable: ``
SecondDataTable: ``
MergeMode: Variables.MergeMode.AddExtraColumns
```

### JoinDataTable
Joins two data tables (Inner, Left, Right, Full Outer).

```
Variables.JoinDataTable
FirstDataTable: ``
SecondDataTable: ``
JoinOperation: Variables.JoinOperationType.Inner
JoinParameters: ``
JoinedDataTable=> JoinedDataTable
```

### GenerateDataTableFromCSV.ReadPredefinedSeparator
Creates a data table from CSV text.

```
Variables.GenerateDataTableFromCSV.ReadPredefinedSeparator
CSVText: ``
TrimFields: True
FirstLineContainsColumnNames: False
ReadFieldsAsText: False
ColumnsSeparator: Variables.CSVColumnsSeparator.SystemDefault
CSVTable=> CSVTable
```

### ConvertDataTableToCSV.DataTableToCSVCommonSeparator
Converts a data table to CSV format.

```
Variables.ConvertDataTableToCSV.DataTableToCSVCommonSeparator
DataTable: ``
IncludeColumnNames: False
ColumnsSeparator: Variables.CSVColumnsSeparator.SystemDefault
CSVText=> CSVText
```

---

## Variables (General)

### TruncateNumber.GetIntegerPart
Returns the integer part of a number.

```
Variables.TruncateNumber.GetIntegerPart
Number: ``
Result=> TruncatedValue
```

### GenerateRandomNumber.RandomNumber
Generates a random number within a range.

```
Variables.GenerateRandomNumber.RandomNumber
MinimumValue: 0
MaximumValue: 100
RandomNumber=> RandomNumber
```

### ClearList
Clears all items from a list.

```
Variables.ClearList
List: ``
```

### RemoveItemFromList.RemoveItemFromListByIndex
Removes an item by index.

```
Variables.RemoveItemFromList.RemoveItemFromListByIndex
ItemIndex: ``
List: ``
```

### SortList.SortList
Sorts a list.

```
Variables.SortList.SortList
List: ``
```

### ShuffleList
Randomizes the order of list items.

```
Variables.ShuffleList
List: ``
```

### MergeLists
Merges two lists into one.

```
Variables.MergeLists
FirstList: ``
SecondList: ``
OutputList=> OutputList
```

### ReverseList
Reverses the order of list items.

```
Variables.ReverseList
List: ``
```

### RemoveDuplicateItemsFromList
Removes duplicate items from a list.

```
Variables.RemoveDuplicateItemsFromList
List: ``
IgnoreCase: False
```

### FindCommonListItems
Finds intersection between two lists.

```
Variables.FindCommonListItems
FirstList: ``
SecondList: ``
OutputList=> IntersectionList
```

### SubtractLists
Removes second list items from first list.

```
Variables.SubtractLists
FirstList: ``
SecondList: ``
OutputList=> ListDifference
```

### RetrieveDataTableColumnIntoList
Extracts a column into a list.

```
Variables.RetrieveDataTableColumnIntoList
DataTable: ``
ColumnNameOrIndex: ``
ColumnAsList=> ColumnAsList
```

### ConvertJsonToCustomObject
Parses JSON into a custom object.

```
Variables.ConvertJsonToCustomObject
Json: ``
CustomObject=> JsonAsCustomObject
```

### ConvertCustomObjectToJson
Converts a custom object to JSON string.

```
Variables.ConvertCustomObjectToJson
CustomObject: ``
Json=> CustomObjectAsJson
```

### AddItemToList
Adds an item to a list.

```
Variables.AddItemToList
Item: ``
List: ``
```

### CreateNewList
Creates a new empty list.

```
Variables.CreateNewList
List=> List
```

### IncreaseVariable
Increments a numeric variable.

```
Variables.IncreaseVariable
Value: ``
IncrementValue: ``
```

### DecreaseVariable
Decrements a numeric variable.

```
Variables.DecreaseVariable
Value: ``
DecrementValue: ``
```

### SET
Assigns a value to a variable.

```
SET NewVar TO ``
```

---

## Conditionals

### IF
```
IF (``) = (``) THEN
```

### ELSE IF
```
ELSE IF (``) = (``) THEN
```

### ELSE
```
ELSE
```

### END IF
```
END
```

### SWITCH
```
CASE = (``)
DEFAULT
END SWITCH ``
```

---

## Loops

### For Loop
```
LoopIndex FROM `` TO `` STEP ``
```

### For Each Loop
```
FOREACH CurrentItem IN ``
```

### While Loop
```
WHILE (``) = (``)
```

### End Loop
```
END LOOP
```

### Exit Loop
```
EXIT LOOP
```

### Next Loop
```
NEXT LOOP
```

---

## Flow Control

### IfSafeStop
Stops execution conditionally.

```
IF (FlowControl.IfSafeStop ShouldStop: True) THEN
END
```

### ThrowCustomError
Throws a custom error with code and message.

```
FlowControl.ThrowCustomError
CustomErrorCode: ``
CustomErrorMessage: ``
```

### ENDREGION / LABEL
Defines a labeled region for jumps.

```
**REGION LABEL x
```

### GOTO
Jumps to a labeled region.

```
GOTO x
```

### EXIT FUNCTION
Exits the current function/subflow.

```
EXIT FUNCTION
```

### ERROR => LastError
Captures the last error.

```
ERROR => LastError
```

### WAIT
Pauses execution for specified time.

```
WAIT ``
```

### CALL
Calls a subflow.

```
CALL Subflow_1
```

### BLOCK ON ERROR
Handles errors in a block.

```
BLOCK ON ERROR
THROW ERROR
END
```

### **REGION / **ENDREGION
Defines a collapsible region.

```
**REGION
**ENDREGION
```

---

## Run Flow

### External.RunFlow
Runs another PAD flow by ID.

```
@@flowname: 'test'
External.RunFlow
FlowId: 'f3507a9a-5ff2-4552-bdb5-30cb07a04342'
WaitToComplete: True
```

---

## System

### IfProcess.ProcessIsRunning
Checks if a process is running.

```
IF (System.IfProcess.ProcessIsRunning ProcessName: ``) THEN
END
```

### WaitForProcess.ProcessToStart
Waits for a process to start.

```
WAIT (System.WaitForProcess.ProcessToStart ProcessName: ``)
```

### RunApplication.RunApplication
Runs an application.

```
System.RunApplication.RunApplication
ApplicationPath: ``
WindowStyle: System.ProcessWindowStyle.Normal
ProcessId=> AppProcessId
```

### TerminateProcess.TerminateProcessByName
Terminates a process by name.

```
System.TerminateProcess.TerminateProcessByName
ProcessName: ``
```

### Ping
Pings a host.

```
System.Ping
HostName: ``
Timeout: 5000
PingResult=> PingResult
RoundTripTime=> RoundTripTime
```

### SetEnvironmentVariable
Sets an environment variable.

```
System.SetEnvironmentVariable
Name: ``
Value: ``
Type: System.EnvironmentVariableType.User
```

### GetEnvironmentVariable.GetEnvironmentVariable
Gets an environment variable.

```
System.GetEnvironmentVariable.GetEnvironmentVariable
Name: ``
Value=> EnvironmentVariableValue
```

### DeleteEnvironmentVariable
Deletes an environment variable.

```
System.DeleteEnvironmentVariable
Name: ``
Type: System.EnvironmentVariableType.User
```

---

## Workstation

### PrintDocument
Prints a document.

```
Workstation.PrintDocument
DocumentPath: ``
```

### GetDefaultPrinter
Gets the default printer name.

```
Workstation.GetDefaultPrinter
PrinterName=> PrinterName
```

### SetDefaultPrinter
Sets the default printer.

```
Workstation.SetDefaultPrinter
PrinterName: ``
```

### ShowDesktop
Shows or minimizes the desktop.

```
Workstation.ShowDesktop
DesktopOperation: System.DesktopOperation.Show
```

### LockWorkstation
Locks the workstation.

```
Workstation.LockWorkstation
```

### PlaySound.PlaySystemSound
Plays a system sound.

```
Workstation.PlaySound.PlaySystemSound
SystemSound: System.SystemSound.Asterisk
```

### EmptyRecycleBin
Empties the recycle bin.

```
Workstation.EmptyRecycleBin
```

### TakeScreenshot.TakeScreenshot
Takes a screenshot.

```
Workstation.TakeScreenshot.TakeScreenshot
```

### ControlScreenSaver
Enables or disables screen saver.

```
Workstation.ControlScreenSaver
ScreenSaverAction: System.ScreenSaverAction.Enable
```

### GetScreenResolution
Gets the screen resolution.

```
Workstation.GetScreenResolution
MonitorNumber: ``
MonitorWidth=> MonitorWidth
MonitorHeight=> MonitorHeight
MonitorBitCount=> MonitorBitCount
MonitorFrequency=> MonitorFrequency
```

### SetScreenResolution
Sets the screen resolution.

```
Workstation.SetScreenResolution
MonitorNumber: ``
MonitorWidth: ``
MonitorHeight: ``
MonitorBitCount: ``
MonitorFrequency: ``
```

---

## External

### LogOffUser
Logs off the current user.

```
External.LogOffUser
Force: False
```

### ShutdownComputer.Shutdown
Shuts down the computer.

```
External.ShutdownComputer.Shutdown
Force: False
```

---

## Scripting

### RunDOSCommand.RunDOSCommand
Runs a DOS command or application.

```
Scripting.RunDOSCommand.RunDOSCommand
DOSCommandOrApplication: ``
StandardOutput=> CommandOutput
StandardError=> CommandErrorOutput
ExitCode=> CommandExitCode
```

### RunVBScript.RunVBScript
Runs a VBScript.

```
Scripting.RunVBScript.RunVBScript
VBScriptCode: $''''''
ScriptOutput=> VBScriptOutput
```

### RunJavascript.RunJavascript
Runs JavaScript.

```
Scripting.RunJavascript.RunJavascript
JavascriptCode: $''''''
ScriptOutput=> JavascriptOutput
```

### RunPowershellScript.RunScript
Runs a PowerShell script.

```
Scripting.RunPowershellScript.RunScript
Script: $''''''
ScriptOutput=> PowershellOutput
```

### RunPythonScript
Runs a Python script.

```
Scripting.RunPythonScript
PythonCode: ``
PythonVersion: System.PythonVersion.Python2
ScriptOutput=> PythonScriptOutput
```

### RunDotNetScript
Runs a .NET script (C# or VB.NET).

```
Scripting.RunDotNetScript
Language: System.DotNetActionLanguageType.CSharp
```

---

## File

### IfFile.Exists
Checks if a file exists.

```
IF (File.IfFile.Exists File: ``) THEN
END
```

### WaitForFile.Created
Waits for a file to be created.

```
WAIT (File.WaitForFile.Created File: ``)
```

### Copy
Copies files to a destination.

```
File.Copy
Files: ``
Destination: ``
IfFileExists: File.IfExists.DoNothing
CopiedFiles=> CopiedFiles
```

### Move
Moves files to a destination.

```
File.Move
Files: ``
Destination: ``
IfFileExists: File.IfExists.DoNothing
MovedFiles=> MovedFiles
```

### Delete
Deletes files.

```
File.Delete
Files: ``
```

### RenameFiles.Rename
Renames files.

```
File.RenameFiles.Rename
Files: ``
NewName: ``
KeepExtension: True
IfFileExists: File.IfExists.DoNothing
RenamedFiles=> RenamedFiles
```

### ReadTextFromFile.ReadText
Reads text from a file.

```
File.ReadTextFromFile.ReadText
File: ``
Encoding: File.TextFileEncoding.UTF8
Content=> FileContents
```

### WriteText
Writes text to a file.

```
File.WriteText
File: ``
AppendNewLine: True
IfFileExists: File.IfFileExists.Overwrite
Encoding: File.FileEncoding.Unicode
```

### ReadFromCSVFile.ReadCSV
Reads a CSV file into a data table.

```
File.ReadFromCSVFile.ReadCSV
CSVFile: ``
Encoding: File.CSVEncoding.UTF8
TrimFields: True
FirstLineContainsColumnNames: False
ColumnsSeparator: File.CSVColumnsSeparator.SystemDefault
CSVTable=> CSVTable
```

### WriteToCSVFile.WriteCSV
Writes a data table to CSV file.

```
File.WriteToCSVFile.WriteCSV
VariableToWrite: ``
CSVFile: ``
CsvFileEncoding: File.CSVEncoding.UTF8
IncludeColumnNames: False
IfFileExists: File.IfFileExists.Overwrite
ColumnsSeparator: File.CSVColumnsSeparator.SystemDefault
```

### GetPathPart
Extracts parts of a file path.

```
File.GetPathPart
File: ``
RootPath=> RootPath
Directory=> Directory
FileName=> FileName
FileNameWithoutExtension=> FileNameNoExtension
Extension=> FileExtension
```

### GetTempPath
Gets the temp folder path.

```
File.GetTempPath
TempFile=> TempFile
```

### ConvertToBase64
Converts a file to Base64.

```
File.ConvertToBase64
File: ``
Base64Text=> Base64Text
```

### ConvertFromBase64
Converts Base64 back to a file.

```
File.ConvertFromBase64
Base64Text: ``
File: ``
IfFileExists: File.IfExists.DoNothing
```

### ConvertToBinary
Converts a file to binary data.

```
File.ConvertToBinary
File: ``
BinaryData=> BinaryData
```

### ConvertFromBinary
Converts binary data to a file.

```
File.ConvertFromBinary
BinaryData: BinaryData
File: ``
IfFileExists: File.IfExists.DoNothing
```

---

## Folder

### IfFolderExists.Exists
Checks if a folder exists.

```
IF (Folder.IfFolderExists.Exists Path: ``) THEN
END
```

### GetFiles
Gets files in a folder.

```
Folder.GetFiles
Folder: ``
FileFilter: $'''*.*'
IncludeSubfolders: False
FailOnAccessDenied: True
SortBy1: Folder.SortBy.NoSort
SortDescending1: False
SortBy2: Folder.SortBy.NoSort
SortDescending2: False
SortBy3: Folder.SortBy.NoSort
SortDescending3: False
Files=> Files
```

### GetSubfolders
Gets subfolders in a folder.

```
Folder.GetSubfolders
Folder: ``
FolderFilter: $'''*.*'
IncludeSubfolders: False
FailOnAccessDenied: True
SortBy1: Folder.SortBy.NoSort
SortDescending1: False
SortBy2: Folder.SortBy.NoSort
SortDescending2: False
SortBy3: Folder.SortBy.NoSort
SortDescending3: False
Subfolders=> Folders
```

### Create
Creates a folder.

```
Folder.Create
FolderPath: ``
FolderName: ``
Folder=> NewFolder
```

### Delete
Deletes a folder.

```
Folder.Delete
Folder: ``
```

### Empty
Empties a folder.

```
Folder.Empty
Folder: ``
```

### Copy
Copies a folder.

```
Folder.Copy
Folder: ``
Destination: ``
IfFolderExists: Folder.IfExists.DoNothing
CopiedFolder=> CopiedFolder
```

### Move
Moves a folder.

```
Folder.Move
Folder: ``
Destination: ``
MovedFolder=> MovedFolder
```

### Rename
Renames a folder.

```
Folder.Rename
Folder: ``
NewName: ``
RenamedFolder=> RenamedFolder
```

### GetSpecialFolder
Gets a special folder path.

```
Folder.GetSpecialFolder
SpecialFolder: Folder.SpecialFolder.DesktopDirectory
SpecialFolderPath=> SpecialFolderPath
```

---

## Compression

### ZipFiles
Creates a ZIP archive.

```
Compression.ZipFiles
ArchivePath: ``
FilesOrFoldersToZip: ``
CompressionLevel: Compression.CompressionLevel.BestBalanceOfSpeedAndCompression
ArchiveComment: $''''''
ZipFile=> ZipFile
```

### UnzipFiles
Extracts a ZIP archive.

```
Compression.UnzipFiles
ArchivePath: ``
DestinationFolder: ``
```

---

## UI Automation\Data Extraction

### GetWindowDetails
Gets window properties.

```
UIAutomation.GetWindowDetails
Window: ``
ExtractionOperation: UIAutomation.WindowProperties.Title
BringToFront: True
Property=> WindowProperty
```

### GetElementDetails
Gets element attribute values.

```
UIAutomation.GetElementDetails
Element: ``
AttributeName: $'''Own Text'''
BringToFront: True
AttributeValue=> AttributeValue
```

### GetSelectedCheckboxesInWindow.GetSelectedCheckboxes
Gets selected checkboxes in a window.

```
UIAutomation.GetSelectedCheckboxesInWindow.GetSelectedCheckboxes
Control: ``
BringToFront: True
SelectedCheckboxes=> SelectedCheckboxes
```

### GetSelectedRadiobuttonInWindow.GetSelectedRadiobutton
Gets selected radio button in a window.

```
UIAutomation.GetSelectedRadiobuttonInWindow.GetSelectedRadiobutton
Control: ``
BringToFront: True
SelectedRadiobutton=> SelectedRadiobutton
```

### ExtractDataFromWindow.ExtractDataInExcelSpreadsheet
Extracts data from window to Excel.

```
UIAutomation.ExtractDataFromWindow.ExtractDataInExcelSpreadsheet
Control: ``
BringToFront: True
ExcelInstance=> ExcelInstance2
```

### ExtractDataFromTable.ExtractDataFromTableInExcelSpreadsheet
Extracts table data to Excel.

```
UIAutomation.ExtractDataFromTable.ExtractDataFromTableInExcelSpreadsheet
Control: ``
BringToFront: True
ExcelInstance=> ExcelInstance3
```

### TakeScreenshotOfUIElement.TakeScreenshotOfUIElement
Takes a screenshot of a UI element.

```
UIAutomation.TakeScreenshotOfUIElement.TakeScreenshotOfUIElement
Control: ``
```

---

## UI Automation\Form Filling

### FocusTextField
Sets focus to a text field.

```
UIAutomation.FocusTextField
TextField: ``
```

### PopulateTextField
Enters text into a text field.

```
UIAutomation.PopulateTextField.PopulateTextField
TextField: ``
Text: ``
Mode: UIAutomation.PopulateTextMode.Replace
ClickType: UIAutomation.PopulateMouseClickType.SingleClick
```

### PressButton
Clicks a button.

```
UIAutomation.PressButton
Button: ``
Simulate: False
```

### SelectRadioButton
Selects a radio button.

```
UIAutomation.SelectRadioButton
RadioButton: ``
```

### SetCheckboxState
Sets checkbox state (Checked/Unchecked).

```
UIAutomation.SetCheckboxState
Checkbox: ``
CheckboxState: UIAutomation.CheckboxState.Checked
```

### SetDropDownListValueInWindow.ClearDropDownListValue
Clears a dropdown list value.

```
UIAutomation.SetDropDownListValueInWindow.ClearDropDownListValue
DropDownList: ``
```

---

## UI Automation (Advanced)

### IfRemoteDesktopIsAvailable
Checks if remote desktop is available.

```
IF (UIAutomation.IfRemoteDesktopIsAvailable Mode: UIAutomation.CheckRemoteDesktopAvailabilityMode.IsAvailable Control: ``) THEN
END
```

### IfWindowContains.WindowContainsElement
Checks if window contains an element.

```
IF (UIAutomation.IfWindowContains.WindowContainsElement Element: ``) THEN
END
```

### WaitForWindowContent.WindowToContainElement
Waits for window to contain an element.

```
WAIT (UIAutomation.WaitForWindowContent.WindowToContainElement Element: ``)
```

### WaitForRemoteDesktop
Waits for remote desktop.

```
WAIT (UIAutomation.WaitForRemoteDesktop Mode: UIAutomation.CheckRemoteDesktopAvailabilityMode.IsAvailable Control: ``)
```

### IfImage.ExistsOnScreen
Checks if an image exists on screen.

```
IF (UIAutomation.IfImage.ExistsOnScreen Images: `` FindAllImages: False Tolerance: 10 SearchAlgorithm: UIAutomation.ImageFinderAlgorithm.Legacy) THEN
END
```

### UseDesktop
Uses a desktop or remote desktop session.

```
UIAutomation.UseDesktop
Control: ``
ClickType: UIAutomation.DesktopClickType.LeftClick
LaunchNewApplication: True
```

### SelectTab
Selects a tab.

```
UIAutomation.SelectTab
Tab: ``
```

### WaitForImage.ToAppearOnScreen
Waits for an image to appear.

```
WAIT (UIAutomation.WaitForImage.ToAppearOnScreen Images: `` FindAllImages: False Tolerance: 10 SearchAlgorithm: UIAutomation.ImageFinderAlgorithm.Legacy X=> X Y=> Y)
```

### HoverOnElement
Hovers over an element.

```
UIAutomation.HoverOnElement
Element: ``
```

### Click.Click
Clicks an element.

```
UIAutomation.Click.Click
Element: ``
ClickType: UIAutomation.ClickType.LeftClick
MousePositionRelativeToElement: UIAutomation.RectangleEdgePoint.MiddleCenter
OffsetX: 0
OffsetY: 0
```

### SelectMenuOption
Selects a menu option.

```
UIAutomation.SelectMenuOption
Control: ``
```

### DragAndDropElement
Drags and drops an element.

```
UIAutomation.DragAndDropElement
ControlToDrag: ``
ControlToDropOver: ``
ClickType: UIAutomation.DragAndDropClickType.LeftClick
MouseDownOffsetX: 0
MouseDownOffsetY: 0
RectangleEdgePointForMouseDown: UIAutomation.RectangleEdgePoint.MiddleCenter
MouseUpOffsetX: 0
MouseUpOffsetY: 0
RectangleEdgePointForMouseUp: UIAutomation.RectangleEdgePoint.MiddleCenter
```

### ExpandCollapseTreeNode
Expands or collapses a tree node.

```
UIAutomation.ExpandCollapseTreeNode
Control: ``
UseRegex: False
Operation: UIAutomation.TreeNodeOperation.Expand
```

### IfWindow.IsOpen
Checks if a window is open.

```
IF (UIAutomation.IfWindow.IsOpen Window: ``) THEN
END
```

### WaitForWindow.ToOpen
Waits for a window to open.

```
WAIT (UIAutomation.WaitForWindow.ToOpen Window: `` FocusWindow: False)
```

---

## HTTP

### Web.DownloadFromWeb.Download
Downloads content from a URL.

```
Web.DownloadFromWeb.Download
Url: ``
ConnectionTimeout: 30
FollowRedirection: True
ClearCookies: False
UserAgent: $'''Mozilla/5.0 (Windows; U; Windows NT 5.1; en-US; rv:1.8.1.21) Gecko/20100312 Firefox/3.6'''
Encoding: Web.Encoding.AutoDetect
AcceptUntrustedCertificates: False
WebPageText=> WebPageText
```

### Web.InvokeSoapService.InvokeSoapService
Invokes a SOAP web service.

```
Web.InvokeSoapService.InvokeSoapService
Endpoint: ``
RequestBody: ``
ConnectionTimeout: 30
FollowRedirection: True
ClearCookies: False
FailOnErrorStatus: False
UserAgent: $'''Mozilla/5.0 (Windows; U; Windows NT 5.1; en-US; rv:1.8.1.21) Gecko/20100312 Firefox/3.6'''
Encoding: Web.Encoding.AutoDetect
AcceptUntrustedCertificates: False
TrimRequestBody: True
ResponseHeaders=> SoapServiceResponseHeaders
Response=> SoapServiceResponse
StatusCode=> StatusCode
```

### Web.InvokeWebService.InvokeWebService
Invokes a REST web service.

```
Web.InvokeWebService.InvokeWebService
Url: ``
Method: Web.Method.Get
Accept: $'''application/xml'''
ContentType: $'''application/xml'''
ConnectionTimeout: 30
FollowRedirection: True
ClearCookies: False
FailOnErrorStatus: False
EncodeRequestBody: True
UserAgent: $'''Mozilla/5.0 (Windows; U; Windows NT 5.1; en-US; rv:1.8.1.21) Gecko/20100312 Firefox/3.6'''
Encoding: Web.Encoding.AutoDetect
AcceptUntrustedCertificates: False
TrimRequestBody: True
ResponseHeaders=> WebServiceResponseHeaders
Response=> WebServiceResponse
StatusCode=> StatusCode2
```

---

## Browser Automation\Web Data Extraction

### ExtractData
Extracts data from a web page.

```
WebAutomation.ExtractData
BrowserInstance: Browser
Control: $'''PlaceHolder'''
ExtractionParameters: ``
TimeoutInSeconds: 60
ExtractedData=> DataFromWebPage
```

### GetDetailsOfWebPage
Gets web page details.

```
WebAutomation.GetDetailsOfWebPage
BrowserInstance: Browser
DetailsType: WebAutomation.DetailsType.Description
Details=> WebPageProperty
```

### GetDetailsOfElement
Gets element attribute values.

```
WebAutomation.GetDetailsOfElement
BrowserInstance: Browser
Control: ``
AttributeName: $'''Own Text'''
AttributeValue=> AttributeValue
```

### TakeScreenshot
Takes a screenshot of the browser.

```
WebAutomation.TakeScreenshot.TakeScreenshot
BrowserInstance: Browser
```

---

## Browser Automation\Form Filling

### Focus
Sets focus to a control.

```
WebAutomation.Focus.Focus
BrowserInstance: Browser
Control: ``
WaitForPageToLoadTimeout: 60
```

### PopulateTextField.PopulateTextFieldUsePhysicalKeyboard
Enters text into a text field using physical keyboard simulation.

```
WebAutomation.PopulateTextField.PopulateTextFieldUsePhysicalKeyboard
BrowserInstance: Browser
Control: ``
Text: ``
Mode: WebAutomation.PopulateTextMode.Replace
UnfocusAfterPopulate: True
WaitForPageToLoadTimeout: 60
```

### SetCheckboxState.SetCheckboxState
Sets checkbox state.

```
WebAutomation.SetCheckboxState.SetCheckboxState
BrowserInstance: Browser
Control: ``
State: WebAutomation.CheckboxState.Checked
WaitForPageToLoadTimeout: 60
```

### SelectRadioButton.SelectRadioButton
Selects a radio button.

```
WebAutomation.SelectRadioButton.SelectRadioButton
BrowserInstance: Browser
Control: ``
WaitForPageToLoadTimeout: 60
```

### SetDropDownListValue.ClearDropDownListValue
Clears a dropdown list value.

```
WebAutomation.SetDropDownListValue.ClearDropDownListValue
BrowserInstance: Browser
Control: ``
WaitForPageToLoadTimeout: 60
```

### PressButton.PressButton
Clicks a button.

```
WebAutomation.PressButton.PressButton
BrowserInstance: Browser
Control: ``
WaitForPageToLoadTimeout: 60
```

---

## Browser Automation (Additional)

### IfWebPageContains.WebPageContainsElement
Checks if web page contains an element.

```
IF (WebAutomation.IfWebPageContains.WebPageContainsElement BrowserInstance: Browser Control: ``) THEN
END
```

### LaunchInternetExplorer.LaunchInternetExplorer
Launches Internet Explorer.

```
WebAutomation.LaunchInternetExplorer.LaunchInternetExplorer
Url: ``
WindowState: WebAutomation.BrowserWindowState.Normal
ClearCache: False
ClearCookies: False
WaitForPageToLoadTimeout: 60
BrowserInstance=> Browser2
```

### LaunchFirefox.LaunchFirefox
Launches Firefox.

```
WebAutomation.LaunchFirefox.LaunchFirefox
Url: ``
WindowState: WebAutomation.BrowserWindowState.Normal
ClearCache: False
ClearCookies: False
WaitForPageToLoadTimeout: 60
Timeout: 60
BrowserInstance=> Browser3
```

### LaunchChrome.LaunchChrome
Launches Chrome.

```
WebAutomation.LaunchChrome.LaunchChrome
Url: ``
WindowState: WebAutomation.BrowserWindowState.Normal
ClearCache: False
ClearCookies: False
WaitForPageToLoadTimeout: 60
Timeout: 60
BrowserInstance=> Browser4
```

### LaunchEdge.LaunchEdge
Launches Microsoft Edge.

```
WebAutomation.LaunchEdge.LaunchEdge
Url: ``
ClearCache: False
ClearCookies: False
WindowState: WebAutomation.BrowserWindowState.Normal
WaitForPageToLoadTimeout: 60
Timeout: 60
BrowserInstance=> Browser5
```

### CreateNewTab
Creates a new browser tab.

```
WebAutomation.CreateNewTab.CreateNewTab
BrowserInstance: ``
Url: ``
WaitForPageToLoadTimeout: 60
NewBrowserInstance=> NewBrowser
```

### GoToWebPage
Navigates to a URL.

```
WebAutomation.GoToWebPage.GoToWebPage
BrowserInstance: ``
Url: ``
WaitForPageToLoadTimeout: 60
```

### Click (Browser)
Clicks an element in browser.

```
WebAutomation.Click.Click
BrowserInstance: ``
Control: ``
ClickType: WebAutomation.ClickType.LeftClick
MouseClick: True
WaitForPageToLoadTimeout: 60
MousePositionRelativeToElement: WebAutomation.RectangleEdgePoint.MiddleCenter
OffsetX: 0
OffsetY: 0
```

### ClickDownloadLink
Clicks a download link.

```
WebAutomation.ClickDownloadLink
BrowserInstance: ``
Control: ``
DestinationFolder: ``
DownloadedFile=> DownloadedFile
```

### ExecuteJavascript
Executes JavaScript in browser.

```
WebAutomation.ExecuteJavascript
BrowserInstance: ``
Javascript: $'''function ExecuteScript() { /*your code here*/ }'''
Result=> Result
```

### HoverOverElement
Hovers over an element.

```
WebAutomation.HoverOverElement
BrowserInstance: ``
Control: ``
UseActualMouse: False
```

### CloseWebBrowser
Closes the browser.

```
WebAutomation.CloseWebBrowser
BrowserInstance: ``
```

---

## Work Queues

### ProcessWorkQueueItem
Processes items from a work queue.

```
LOOP WHILE (WorkQueues.ProcessWorkQueueItem.ProcessWorkQueueItem WorkQueue: `` WorkQueueItem=> WorkQueueItem)
END
```

### UpdateWorkQueueItem.UpdateWithProcessingNotes
Updates work queue item status.

```
WorkQueues.UpdateWorkQueueItem.UpdateWithProcessingNotes
WorkQueueItem: WorkQueueItem
Status: WorkQueues.WorkQueueItemStatus.Processed
```

### EnqueueWorkQueueItem.WithoutUniqueId
Adds item to work queue.

```
WorkQueues.EnqueueWorkQueueItem.WithoutUniqueId
WorkQueue: ``
Status: WorkQueues.WorkQueueItemEnqueueStatus.Queued
Priority: WorkQueues.WorkQueueItemPriority.Normal
Value: ``
WorkQueueItem=> NewWorkQueueItem
```

### BatchEnqueueWorkQueueItems
Batch adds items to work queue.

```
WorkQueues.BatchEnqueueWorkQueueItems
WorkQueue: ``
WorkQueueItemData: ``
FailedWorkQueueItems=> FailedWorkQueueItems
HasFailedItems=> HasFailedItems
```

### RequeueWorkQueueItem.RequeueWithProcessingNotes
Requeues a work queue item.

```
WorkQueues.RequeueWorkQueueItem.RequeueWithProcessingNotes
WorkQueueItem: ``
DelayUntil: ``
```

### GetWorkQueueItems
Gets items from a work queue.

```
WorkQueues.GetWorkQueueItems
WorkQueue: ``
FilterRows: ``
RowsToReturn: 5000
WorkQueueItems=> WorkQueueItems
```

---

## Excel

### ResizeColumnsOrRows.AutofitSingleColumn
Autofits column width.

```
Excel.ResizeColumnsOrRows.AutofitSingleColumn
Instance: ``
Column: ``
```

### RunMacro
Runs an Excel macro.

```
Excel.RunMacro
Instance: ``
Macro: ``
```

### GetActiveWorksheet
Gets active worksheet info.

```
Excel.GetActiveWorksheet
Instance: ``
Name=> SheetName
Index=> SheetIndex
```

### GetAllWorksheets
Gets all worksheets.

```
Excel.GetAllWorksheets
Instance: ``
Worksheets=> SheetNames
```

### DeleteWorksheet.DeleteWorksheetByName
Deletes a worksheet by name.

```
Excel.DeleteWorksheet.DeleteWorksheetByName
Instance: ``
Name: ``
```

### RenameWorksheet.RenameWorksheetWithName
Renames a worksheet.

```
Excel.RenameWorksheet.RenameWorksheetWithName
Instance: ``
Name: ``
NewName: ``
```

### CopyExcelWorksheet.CopyWorksheetWithName
Copies a worksheet.

```
Excel.CopyExcelWorksheet.CopyWorksheetWithName
SourceInstance: ``
SourceWorksheetName: ``
TargetInstance: ``
TargetWorksheetName: ``
PasteWorksheetPosition: Excel.WorksheetPosition.First
```

### ActivateCellInExcel.ActivateCell
Activates a cell.

```
Excel.ActivateCellInExcel.ActivateCell
Instance: ``
Column: ``
Row: ``
```

### SelectCellsFromExcel.SelectCells
Selects a range of cells.

```
Excel.SelectCellsFromExcel.SelectCells
Instance: ``
StartColumn: ``
StartRow: ``
EndColumn: ``
EndRow: ``
```

### GetSelectedCellRange
Gets selected cell range.

```
Excel.GetSelectedCellRange
Instance: ``
FirstColumnIndex=> FirstColumnIndex
FirstRowIndex=> FirstRowIndex
LastColumnIndex=> LastColumnIndex
LastRowIndex=> LastRowIndex
```

### CopyCellsFromExcel.CopyCell
Copies cells.

```
Excel.CopyCellsFromExcel.CopyCell
Instance: ``
StartColumn: ``
StartRow: ``
```

### PasteCellsToExcel.PasteAt
Pastes cells at location.

```
Excel.PasteCellsToExcel.PasteAt
Instance: ``
Column: ``
Row: ``
```

### DeleteCells.DeleteCell
Deletes cells.

```
Excel.DeleteCells.DeleteCell
Instance: ``
StartColumn: ``
StartRow: ``
ShiftCellsDirection: Excel.ShiftCellsDirection.Left
```

### InsertRow
Inserts a row.

```
Excel.InsertRow
Instance: ``
Index: ``
```

### DeleteRow
Deletes a row.

```
Excel.DeleteRow
Instance: ``
Index: ``
```

### InsertColumn
Inserts a column.

```
Excel.InsertColumn
Instance: ``
Column: ``
```

### DeleteColumn
Deletes a column.

```
Excel.DeleteColumn
Instance: ``
Column: ``
```

### FindAndReplace.FindSingle
Finds and replaces text.

```
Excel.FindAndReplace.FindSingle
Instance: ``
TextToFind: ``
MatchCase: False
MatchEntireCellContents: False
SearchBy: Excel.SearchOrder.Rows
FoundColumnIndex=> FoundColumnIndex
FoundRowIndex=> FoundRowIndex
```

### GetFirstFreeRowOnColumn
Gets first empty row.

```
Excel.GetFirstFreeRowOnColumn
Instance: ``
Column: ``
FirstFreeRowOnColumn=> FirstFreeRowOnColumn
```

### ReadCellFormula.ReadFormulaFromCellCoordinates
Reads cell formula.

```
Excel.ReadCellFormula.ReadFormulaFromCellCoordinates
Instance: ``
Column: ``
Row: ``
CellFormula=> CellFormula
```

### GetTableRange
Gets table range.

```
Excel.GetTableRange
Instance: ``
TableName: ``
IsPivot: False
FirstColumnIndex=> FirstColumnIndex2
FirstRowIndex=> FirstRowIndex2
LastColumnIndex=> LastColumnIndex2
LastRowIndex=> LastRowIndex2
```

### AutoFillCells.AutoFillNamedCells
Autofills cells.

```
Excel.AutoFillCells.AutoFillNamedCells
Instance: ``
SourceCellName: ``
DestinationCellName: ``
```

### AppendCells.AppendCellsActiveSheetColumn
Appends cells to column.

```
Excel.AppendCells.AppendCellsActiveSheetColumn
Instance: ``
```

### LookupRange.LookupRangeNamedCellNonArray
Lookup range value.

```
Excel.LookupRange.LookupRangeNamedCellNonArray
LookupValue: ``
CellName: ``
ValuesCellName: ``
Result=> LookupResult
```

### SetColor.SetColorSingleCellPredefined
Sets cell color.

```
Excel.SetColor.SetColorSingleCellPredefined
Instance: ``
StartColumn: ``
StartRow: ``
ColorName: ``
```

### LaunchExcel.LaunchUnderExistingProcess
Launches Excel.

```
Excel.LaunchExcel.LaunchUnderExistingProcess
Visible: True
UseMachineLocale: False
Instance=> ExcelInstance2
```

### Attach (Excel)
Attaches to running Excel.

```
Excel.Attach
DocumentName: ``
Instance=> ExcelInstance3
```

### ReadFromExcel.ReadCell
Reads cell value.

```
Excel.ReadFromExcel.ReadCell
Instance: ``
StartColumn: ``
StartRow: ``
GetCellContentsMode: Excel.GetCellContentsMode.TypedValues
CellValue=> ExcelData
```

### GetActiveCell
Gets active cell.

```
Excel.GetActiveCell
Instance: ``
ActiveCellColumnIndex=> ActiveCellColumnIndex
ActiveCellRowIndex=> ActiveCellRowIndex
```

### SaveExcel.Save
Saves Excel file.

```
Excel.SaveExcel.Save
Instance: ``
```

### WriteToExcel.WriteCell
Writes to cell.

```
Excel.WriteToExcel.WriteCell
Instance: ``
Value: ``
Column: ``
Row: ``
```

### CloseExcel.Close
Closes Excel.

```
Excel.CloseExcel.Close
Instance: ``
```

### SetActiveWorksheet.ActivateWorksheetByName
Activates worksheet.

```
Excel.SetActiveWorksheet.ActivateWorksheetByName
Instance: ``
Name: ``
```

### AddWorksheet
Adds new worksheet.

```
Excel.AddWorksheet
Instance: ``
Name: ``
WorksheetPosition: Excel.WorksheetPosition.First
```

### GetFirstFreeColumnRow
Gets first free row/column.

```
Excel.GetFirstFreeColumnRow
Instance: ``
FirstFreeColumn=> FirstFreeColumn
FirstFreeRow=> FirstFreeRow
```

### GetColumnName
Gets column letter from index.

```
Excel.GetColumnName
CellColumnIndex: ``
ColumnName=> ColumnName
```

### ClearCellsFromExcel.ClearCells
Clears cells.

```
Excel.ClearCellsFromExcel.ClearCells
Instance: ``
StartColumn: ``
StartRow: ``
EndColumn: ``
EndRow: ``
```

### SortCellsFromExcel.SortWorksheet
Sorts worksheet.

```
Excel.SortCellsFromExcel.SortWorksheet
Instance: ``
SortParameters: { ^['Column1', 'Column2'] }
FirstRowIsHeader: False
```

### FilterCellsFromExcel.FilterSimpleWorksheet
Filters worksheet.

```
Excel.FilterCellsFromExcel.FilterSimpleWorksheet
Instance: ``
Column: ``
SimpleFilterValues: []
```

### ClearFilterFromExcel.ClearFilterWorksheet
Clears filters.

```
Excel.ClearFilterFromExcel.ClearFilterWorksheet
Instance: ``
```

### GetEmptyCellFromExcel.GetEmptyCellsNamedCellFirstEmptyCell
Finds empty cell.

```
Excel.GetEmptyCellFromExcel.GetEmptyCellsNamedCellFirstEmptyCell
EmptyCellsSearchDirection: Excel.EmptyCellsSearchDirection.Rows
NamedCell: ``
EmptyCellColumnIndex=> EmptyCellColumnIndex
EmptyCellRowIndex=> EmptyCellRowIndex
```

---

## Word

### LaunchWord.Launch
Launches Word.

```
Word.LaunchWord.Launch
Visible: True
Instance=> WordInstance
```

### Attach (Word)
Attaches to running Word.

```
Word.Attach
DocumentName: ``
Instance=> WordInstance2
```

### SaveWord.Save
Saves Word document.

```
Word.SaveWord.Save
Instance: ``
```

### CloseWord.Close
Closes Word.

```
Word.CloseWord.Close
Instance: ``
```

### ReadFromWord.Read
Reads Word document.

```
Word.ReadFromWord.Read
WordData=> WordData
```

### WriteToWord.WriteStartOfDocument
Writes to beginning of document.

```
Word.WriteToWord.WriteStartOfDocument
Instance: ``
Text: ``
AppendNewLine: False
```

### InsertImageToWord.InsertImageDocumentStartFromFile
Inserts image.

```
Word.InsertImageToWord.InsertImageDocumentStartFromFile
Instance: ``
Path: ``
```

### FindAndReplaceWord.FindAndReplaceSingle
Find and replace in Word.

```
Word.FindAndReplaceWord.FindAndReplaceSingle
Instance: ``
TextToFind: ``
TextToReplaceWith: ``
MatchCase: False
MatchEntireWord: False
```

---

## Database

### Connect
Connects to database.

```
Database.Connect
ConnectionString: ``
Connection=> SQLConnection
```

### ExecuteSqlStatement.Execute
Executes SQL query.

```
Database.ExecuteSqlStatement.Execute
Connection: SQLConnection
Statement: ``
Timeout: 30
Result=> QueryResult
```

### Close
Closes database connection.

```
Database.Close
Connection: SQLConnection
```

---

## Email

### RetrieveEmails.Retrieve
Retrieves emails via IMAP.

```
Email.RetrieveEmails.Retrieve
IMAPServer: ``
Port: 993
EnableSSL: True
Username: ``
Password: ``
AcceptUntrustedCertificates: False
MailFolder: ``
MailsToRetrieve: Email.RetrieveMessagesMode.All
MarkAsRead: True
RetrievedEmails=> RetrievedEmails
```

### ProcessEmails.Move
Moves emails.

```
Email.ProcessEmails.Move
IMAPServer: ``
Port: 993
EnableSSL: True
Username: ``
Password: ``
AcceptUntrustedCertificates: False
EmailsToProcess: ``
MailFolder: ``
```

### SendEmail.Send
Sends email via SMTP.

```
Email.SendEmail.Send
SMTPServer: ``
Port: 25
EnableSSL: False
AcceptUntrustedCertificates: False
SendFrom: ``
SendTo: ``
Body: $''''''
IsBodyHtml: False
```

---

## Exchange

### ConnectToExchangeServer.Connect
Connects to Exchange.

```
Exchange.ConnectToServer.Connect
ServerVersion: Exchange.ServerVersion.Exchange2013_SP1
EmailAddress: ``
Timeout: 30
Connection=> ExchangeConnection
```

### RetrieveExchangeMessages.RetrieveEmails
Retrieves Exchange emails.

```
Exchange.RetrieveExchangeMessages.RetrieveEmails
Connection: ExchangeConnection
ExchangeFolder: Exchange.Folder.Inbox
RetrieveMode: Exchange.RetrieveMessagesMode.Unread
MarkAsRead: True
EmailMessages=> RetrievedEmails2
```

### SendMessage
Sends Exchange message.

```
Exchange.SendMessage
Connection: ExchangeConnection
SendFrom: ``
SendTo: ``
IsBodyHtml: False
```

### ProcessExchangeMessages.MoveEmails
Moves Exchange emails.

```
Exchange.ProcessExchangeMessages.MoveEmails
Connection: ExchangeConnection
EmailsToProcess: ``
ExchangeFolder: Exchange.Folder.Inbox
```

---

## Outlook

### Launch
Launches Outlook.

```
Outlook.Launch
Instance=> OutlookInstance
```

### RetrieveEmailMessages.RetrieveEmails
Retrieves Outlook emails.

```
Outlook.RetrieveEmailMessages.RetrieveEmails
Instance: OutlookInstance
Account: ``
MailFolder: ``
EmailsToRetrieve: Outlook.RetrieveMessagesMode.All
MarkAsRead: True
ReadBodyAsHtml: False
Messages=> RetrievedEmails3
```

### SendEmailThroughOutlook.SendEmail
Sends Outlook email.

```
Outlook.SendEmailThroughOutlook.SendEmail
Instance: OutlookInstance
Account: ``
SendTo: ``
IsBodyHtml: False
IsDraft: False
```

### ProcessEmailMessages.MoveEmails
Moves Outlook emails.

```
Outlook.ProcessEmailMessages.MoveEmails
Instance: OutlookInstance
Account: ``
EmailsToProcess: ``
MailFolder: ``
```

### SaveOutlookEmailMessages.SaveEmails
Saves Outlook emails.

```
Outlook.SaveOutlookEmailMessages.SaveEmails
Instance: OutlookInstance
Account: ``
EmailsToSave: ``
SaveFormat: Outlook.MessageType.OutlookMessageFormatUnicode
SaveEmailsTo: ``
MessagesFiles=> StoredMessagesFiles
```

### RespondToMailMessage.ReplyToEmail
Replies to email.

```
Outlook.RespondToMailMessage.ReplyToEmail
Instance: OutlookInstance
Account: ``
MailMessage: ``
Body: $''''''
```

### Close
Closes Outlook.

```
Outlook.Close
Instance: OutlookInstance
```

---

## Display

### ShowMessageDialog.ShowMessage
Shows message box.

```
Display.ShowMessageDialog.ShowMessage
Icon: Display.Icon.None
Buttons: Display.Buttons.OK
DefaultButton: Display.DefaultButton.Button1
IsTopMost: False
ButtonPressed=> ButtonPressed
```

### InputDialog
Shows input dialog.

```
Display.InputDialog
InputType: Display.InputType.SingleLine
IsTopMost: False
UserInput=> UserInput
ButtonPressed=> ButtonPressed2
```

### SelectDateDialog.SelectDate
Shows date picker.

```
Display.SelectDateDialog.SelectDate
DateDialogFormat: Display.DateDialogFormat.DateOnly
IsTopMost: False
SelectedDate=> SelectedDate
ButtonPressed=> ButtonPressed3
```

### SelectFromListDialog.SelectFromList
Shows list selection.

```
Display.SelectFromListDialog.SelectFromList
List: ``
IsTopMost: False
AllowEmpty: False
SelectedItem=> SelectedItem
SelectedIndex=> SelectedIndex
ButtonPressed=> ButtonPressed4
```

### SelectFileDialog.SelectFile
Shows file picker.

```
Display.SelectFileDialog.SelectFile
IsTopMost: False
CheckIfFileExists: False
SelectedFile=> SelectedFile
ButtonPressed=> ButtonPressed5
```

### SelectFolder
Shows folder picker.

```
Display.SelectFolder
IsTopMost: False
SelectedFolder=> SelectedFolder
ButtonPressed=> ButtonPressed6
```

### ShowCustomDialog
Shows custom dialog.

```
Display.ShowCustomDialog
CardTemplateJson: '''{ "type": "AdaptiveCard", "version": "1.4" }'''
CustomFormData=> CustomFormData
ButtonPressed=> ButtonPressed7
```

---

## Mouse and Keyboard

### BlockInput
Blocks keyboard/mouse input.

```
MouseAndKeyboard.BlockInput
BlockIt: True
```

### GetMousePosition
Gets mouse position.

```
MouseAndKeyboard.GetMousePosition
RelativeTo: MouseAndKeyboard.MousePositionRelativeTo.Screen
X=> MousePosX
Y=> MousePosY
```

### MoveMouse
Moves mouse to coordinates.

```
MouseAndKeyboard.MoveMouse
X: ``
Y: ``
RelativeTo: MouseAndKeyboard.PositionRelativeTo.Screen
MovementStyle: MouseAndKeyboard.MovementStyle.Instant
```

### MoveMouseToImage.MoveMouseToImage
Moves mouse to image.

```
MouseAndKeyboard.MoveMouseToImage.MoveMouseToImage
Images: ``
SearchForImageOn: MouseAndKeyboard.SearchTarget.EntireScreen
MousePositionOnImage: MouseAndKeyboard.PositionOnImage.MiddleCenter
OffsetX: 0
OffsetY: 0
Tolerance: 10
MovementStyle: MouseAndKeyboard.MovementStyle.Instant
Occurence: 1
Timeout: 5
X=> X
Y=> Y
```

### MoveMouseToTextOnScreenWithOCR.WaitForTextToAppearAndMoveMouseToTextOnScreenWithWindowsOcr
Moves mouse to OCR-detected text.

```
MouseAndKeyboard.MoveMouseToTextOnScreenWithOCR.WaitForTextToAppearAndMoveMouseToTextOnScreenWithWindowsOcr
TextToFind: ``
IsRegEx: False
WindowsOcrLanguage: MouseAndKeyboard.WindowsOcrLanguage.English
Occurence: 1
SearchForTextOn: MouseAndKeyboard.SearchTarget.EntireScreen
MovementStyle: MouseAndKeyboard.MovementStyle.Instant
Timeout: 5
PositionRelativeToText: MouseAndKeyboard.PositionOnImage.MiddleCenter
OffsetX: 0
OffsetY: 0
X=> LocationOfTextFoundX
Y=> LocationOfTextFoundY
Width=> WidthOfTextFound
Height=> HeightOfTextFound
```

### SendMouseClick.Click
Sends mouse click.

```
MouseAndKeyboard.SendMouseClick.Click
ClickType: MouseAndKeyboard.MouseClickType.LeftClick
MillisecondsDelay: 0
```

### SendKeys.FocusAndSendKeys
Sends keyboard input.

```
MouseAndKeyboard.SendKeys.FocusAndSendKeys
TextToSend: ``
DelayBetweenKeystrokes: 10
SendTextAsHardwareKeys: False
```

### PressReleaseKey.PressKey
Presses a key.

```
MouseAndKeyboard.PressReleaseKey.PressKey
Control: False
Alt: False
Shift: False
Win: False
```

### SetKeyState
Sets key state (CapsLock, NumLock, etc).

```
MouseAndKeyboard.SetKeyState
Key: MouseAndKeyboard.MultiStateKey.CapsLock
State: MouseAndKeyboard.KeyState.ModeOn
```

### WaitForMouse.WaitForMouseToBecome
Waits for mouse state.

```
WAIT (MouseAndKeyboard.WaitForMouse.WaitForMouseToBecome MousePointerState: MouseAndKeyboard.MousePointerState.Arrow)
```

### GetKeyboardLayout
Gets keyboard layout.

```
MouseAndKeyboard.GetKeyboardLayout
KeyboardLayoutId=> KeyboardLayoutId
```

### WaitForShortcutKey.WaitForShortcutKey
Waits for shortcut key combo.

```
MouseAndKeyboard.WaitForShortcutKey.WaitForShortcutKey
InputKeys: ['Ctrl+A']
IndexOfShortcutKeyPressed=> IndexOfShortcutKeyPressed
```

---

## Clipboard

### GetText
Gets text from clipboard.

```
Clipboard.GetText
Text=> ClipboardText
```

### SetText
Sets clipboard text.

```
Clipboard.SetText
Text: ``
```

### Clear
Clears clipboard.

```
Clipboard.Clear
```

### AppendLine
Appends line to text.

```
Text.AppendLine
Text: ``
LineToAppend: $''''''
Result=> Result3
```

---

## Text Manipulation

### GetSubtext.GetSubtext
Extracts substring.

```
Text.GetSubtext.GetSubtext
Text: ``
CharacterPosition: ``
NumberOfChars: ``
Subtext=> Subtext
```

### CropText.CropTextBeforeFlag
Crops text before flag.

```
Text.CropText.CropTextBeforeFlag
Text: ``
ToFlag: ``
IgnoreCase: False
CroppedText=> CroppedText
IsFlagFound=> IsFlagFound
```

### Pad
Pads text.

```
Text.Pad
Text: $''''''
PadPosition: Text.PadPosition.Left
TotalLength: 10
PaddedText=> PaddedText
```

### Trim
Trims text.

```
Text.Trim
Text: $''''''
TrimOption: Text.TrimOption.Both
TrimmedText=> TrimmedText
```

### Reverse
Reverses text.

```
Text.Reverse
Text: ``
ReversedText=> ReversedText
```

### ChangeCase
Changes text case.

```
Text.ChangeCase
Text: $''''''
NewCase: Text.CaseOption.UpperCase
Result=> TextWithNewCase
```

### ToNumber
Converts text to number.

```
Text.ToNumber
Text: ``
Number=> TextAsNumber
```

### FromNumber
Converts number to text.

```
Text.FromNumber
Number: ``
DecimalPlaces: 2
UseThousandsSeparator: True
FormattedNumber=> FormattedNumber
```

### ConvertTextToDateTime.ToDateTime
Converts text to datetime.

```
Text.ConvertTextToDateTime.ToDateTime
Text: ``
DateTime=> TextAsDateTime
```

### Random
Generates random text.

```
Text.Random
UseUpperCaseLetters: True
UseLowerCaseLetters: True
UseDigits: True
UseSymbols: True
MinimumLength: 6
MaximumLength: 10
RandomText=> RandomText
```

### JoinText.Join
Joins text list.

```
Text.JoinText.Join
List: ``
Result=> JoinedText
```

### SplitText.Split
Splits text.

```
Text.SplitText.Split
Text: ``
StandardDelimiter: Text.StandardDelimiter.Space
DelimiterTimes: 1
Result=> TextList
```

### ParseText.ParseForFirstOccurrence
Finds text position.

```
Text.ParseText.ParseForFirstOccurrence
Text: ``
TextToFind: ``
StartingPosition: 0
IgnoreCase: False
OccurrencePosition=> Position
```

### Replace
Replaces text.

```
Text.Replace
Text: ``
TextToFind: ``
IsRegEx: False
IgnoreCase: False
ReplaceWith: ``
ActivateEscapeSequences: False
Result=> Replaced
```

### EscapeForRegularExpression
Escapes text for regex.

```
Text.EscapeForRegularExpression
Text: ``
EscapedText=> EscapedText
```

### RecognizeEntitiesInText
Recognizes entities (dates, etc).

```
Text.RecognizeEntitiesInText
Text: ``
Mode: Text.RecognizerMode.DateTime
Language: Text.RecognizerLanguage.English
RecognizedEntities=> RecognizedEntities
```

### CreateHTMLContent
Creates HTML content.

```
Text.CreateHTMLContent
HtmlEditor: ``
HtmlContent=> HtmlContent
```

---

## DateTime

### Add
Adds time to datetime.

```
DateTime.Add
DateTime: ``
TimeToAdd: ``
TimeUnit: DateTime.TimeUnit.Seconds
ResultedDate=> ResultedDate
```

### Subtract
Subtracts datetime.

```
DateTime.Subtract
FromDate: ``
SubstractDate: ``
TimeUnit: DateTime.DifferenceTimeUnit.Days
TimeDifference=> TimeDifference
```

### GetCurrentDateTime.Local
Gets current datetime.

```
DateTime.GetCurrentDateTime.Local
DateTimeFormat: DateTime.DateTimeFormat.DateAndTime
CurrentDateTime=> CurrentDateTime
```

---

## PDF

### ExtractTextFromPDF.ExtractText
Extracts text from PDF.

```
Pdf.ExtractTextFromPDF.ExtractText
PDFFile: ``
DetectLayout: False
ExtractedText=> ExtractedPDFText
```

### ExtractTablesFromPDF.ExtractTables
Extracts tables from PDF.

```
Pdf.ExtractTablesFromPDF.ExtractTables
PDFFile: ``
MultiPageTables: True
SetFirstRowAsHeader: True
ExtractedPDFTables=> ExtractedPDFTables
```

### ExtractImagesFromPDF.ExtractImages
Extracts images from PDF.

```
Pdf.ExtractImagesFromPDF.ExtractImages
PDFFile: ``
ImagesName: ``
ImagesFolder: ``
```

### ExtractPages
Extracts PDF pages.

```
Pdf.ExtractPages
PDFFile: ``
PageSelection: ``
ExtractedPDFPath: ``
IfFileExists: Pdf.IfFileExists.AddSequentialSuffix
ExtractedPDFFile=> ExtractedPDF
```

### MergeFiles
Merges PDF files.

```
Pdf.MergeFiles
PDFFiles: ``
MergedPDFPath: ``
IfFileExists: Pdf.IfFileExists.AddSequentialSuffix
PasswordDelimiter: $''','''
MergedPDF=> MergedPDF
```

---

## CMD

### Open.Open
Opens CMD session.

```
Cmd.Open.Open
Session=> CmdSession
```

### ReadFromCmdSession.Read
Reads CMD output.

```
Cmd.ReadFromCmdSession.Read
Session: CmdSession
CmdOutput=> CmdOutput
```

### Write
Sends command to CMD.

```
Cmd.Write
Session: CmdSession
Command: ``
SendEnter: True
```

### WaitForText
Waits for text in CMD.

```
Cmd.WaitForText
Session: CmdSession
Text: ``
IsRegEx: False
IgnoreCase: True
Timeout: 0
```

### Close
Closes CMD session.

```
Cmd.Close
Session=> CmdSession
```

---

## Terminal Emulation

### OpenTerminalSession.OpenSessionUsingReflectionProfile
Opens terminal session.

```
TerminalEmulation.OpenTerminalSession.OpenSessionUsingReflectionProfile
InstallationPath: ``
Profile: ``
Attach: False
Session=> TerminalSession
```

### CloseSession
Closes terminal session.

```
TerminalEmulation.CloseSession
Session: TerminalSession
```

### MoveCursor
Moves cursor in terminal.

```
TerminalEmulation.MoveCursor
Session: TerminalSession
Row: ``
Column: ``
```

### GetTextFromTerminalSession.GetTextFromFieldWithLabel
Gets text by field label.

```
TerminalEmulation.GetTextFromTerminalSession.GetTextFromFieldWithLabel
Session: TerminalSession
FieldLabel: ``
Text=> TerminalText
```

### SetTextOnTerminalSession.SetTextOnFieldWithLabel
Sets text by field label.

```
TerminalEmulation.SetTextOnTerminalSession.SetTextOnFieldWithLabel
Session: TerminalSession
Text: ``
FieldLabel: ``
TreatAtCharacterAsLiteral: False
```

### SendKey
Sends key to terminal.

```
TerminalEmulation.SendKey
Session: TerminalSession
ControlKey: TerminalEmulation.ControlKey.Transmit
```

### WaitForTextOnTerminalSession.WaitForTextOnScreen
Waits for text.

```
TerminalEmulation.WaitForTextOnTerminalSession.WaitForTextOnScreen
Session: TerminalSession
Text: ``
IsRegEx: False
Timeout: 0
```

### FindTextFromTerminalSession
Finds text in terminal.

```
TerminalEmulation.FindTextFromTerminalSession
Session: TerminalSession
Text: ``
IsRegEx: False
ColumnSize: 80
Results=> FindResults
```

---

## OCR

### IfTextOnScreen.TextOnScreenExistsWithWindowsOcr
Checks if text exists on screen.

```
IF (OCR.IfTextOnScreen.TextOnScreenExistsWithWindowsOcr TextToFind: `` IsRegex: False WindowsOcrLanguage: OCR.WindowsOcrLanguage.English SearchForTextOn: OCR.SearchTarget.EntireScreen ImageWidthMultiplier: 1 ImageHeightMultiplier: 1 TextLocationX=> LocationOfTextFoundX2 TextLocationY=> LocationOfTextFoundY2) THEN
END
```

### WaitForTextOnScreen.TextOnScreenToAppearWithWindowsOcr
Waits for text to appear.

```
WAIT (OCR.WaitForTextOnScreen.TextOnScreenToAppearWithWindowsOcr TextToFind: `` IsRegex: False WindowsOcrLanguage: OCR.WindowsOcrLanguage.English SearchForTextOn: OCR.SearchTarget.EntireScreen ImageWidthMultiplier: 1 ImageHeightMultiplier: 1 TextLocationX=> LocationOfTextFoundX3 TextLocationY=> LocationOfTextFoundY3)
```

### ExtractTextWithOCR.ExtractTextFromScreenWithWindowsOcr
Extracts text from screen.

```
OCR.ExtractTextWithOCR.ExtractTextFromScreenWithWindowsOcr
WindowsOcrLanguage: OCR.WindowsOcrLanguage.English
ImageWidthMultiplier: 1
ImageHeightMultiplier: 1
OcrText=> OcrText
```

---

## Cryptography

### EncryptFromFile.EncryptFromFileWithAES
Encrypts a file.

```
Cryptography.EncryptFromFile.EncryptFromFileWithAES
Encoding: Cryptography.EncryptionEncoding.Unicode
FileToEncrypt: ``
EncryptionKey: ``
PaddingMode: Cryptography.PaddingMode.PKCS7
KeySize: Cryptography.AESKeySize.Bits256
EncryptedText=> EncryptedText2
```

### DecryptToFile.DecryptToFileWithAES
Decrypts to file.

```
Cryptography.DecryptToFile.DecryptToFileWithAES
Encoding: Cryptography.EncryptionEncoding.Unicode
TextToDecrypt: ``
DecryptionKey: ``
DecryptToFile: ``
IfFileExists: Cryptography.IfFileExists.AddSequentialSuffix
Padding: Cryptography.PaddingMode.PKCS7
KeySize: Cryptography.AESKeySize.Bits256
DecryptedFile=> DecryptedFile
```

### HashText
Hashes text.

```
Cryptography.HashText
HashAlgorithm: Cryptography.HashAlgorithm.SHA256
Encoding: Cryptography.EncryptionEncoding.Unicode
TextToHash: ``
HashedText=> HashedText
```

### HashFromFile
Hashes file.

```
Cryptography.HashFromFile
HashAlgorithm: Cryptography.HashAlgorithm.SHA256
Encoding: Cryptography.EncryptionEncoding.Unicode
File: ``
HashedText=> HashedText2
```

### HashTextWithKey
HMAC hashes text.

```
Cryptography.HashTextWithKey
HashAlgorithm: Cryptography.KeyedHashAlgorithm.HMACSHA256
Encoding: Cryptography.EncryptionEncoding.Unicode
TextToHash: ``
HashKey: ``
HashedText=> HashedText3
```

### HashFromFileWithKey
HMAC hashes file.

```
Cryptography.HashFromFileWithKey
KeyedHashAlgorithm: Cryptography.KeyedHashAlgorithm.HMACSHA256
Encoding: Cryptography.EncryptionEncoding.Unicode
FileToHash: ``
HashKey: ``
HashedText=> HashedText4
```

### EncryptText.EncryptTextWithAES
Encrypts text.

```
Cryptography.EncryptText.EncryptTextWithAES
Encoding: Cryptography.EncryptionEncoding.Unicode
TextToEncrypt: ``
EncryptionKey: ``
PaddingMode: Cryptography.PaddingMode.PKCS7
KeySize: Cryptography.AESKeySize.Bits256
EncryptedText=> EncryptedText
```

### DecryptText.DecryptTextWithAES
Decrypts text.

```
Cryptography.DecryptText.DecryptTextWithAES
Encoding: Cryptography.EncryptionEncoding.Unicode
TextToDecrypt: ``
DecryptionKey: ``
Padding: Cryptography.PaddingMode.PKCS7
KeySize: Cryptography.AESKeySize.Bits256
DecryptedText=> DecryptedText
```

---

## Services

### IfService.IsRunning
Checks if service is running.

```
IF (Services.IfService.IsRunning Service: ``) THEN
END
```

### WaitForService.Started
Waits for service to start.

```
WAIT (Services.WaitForService.Started Service: ``)
```

### Start
Starts a service.

```
Services.Start
ServiceName: ``
```

### Stop
Stops a service.

```
Services.Stop
ServiceName: ``
```

### Pause
Pauses a service.

```
Services.Pause
ServiceName: ``
```

### Resume
Resumes a service.

```
Services.Resume
ServiceName: ``
```

---

## XML

### RemoveElementAttribute
Removes XML attribute.

```
XML.RemoveElementAttribute
Document: XmlDocument
AttributeName: ``
```

### GetXmlElementValue.GetElementValue
Gets element value.

```
XML.GetXmlElementValue.GetElementValue
Document: XmlDocument
TextValue=> XmlElementValue
```

### ReadFromFile
Reads XML file.

```
XML.ReadFromFile
File: ``
Encoding: XML.FileEncoding.DefaultEncoding
XmlDocument=> XmlDocument
```

### WriteXmlToFile.WriteToFileFormatted
Writes XML to file.

```
XML.WriteXmlToFile.WriteToFileFormatted
File: ``
Xml: ``
Encoding: XML.FileEncoding.DefaultEncoding
Indentation: 2
```

### ExecuteXPathQuery.ExecuteXPath
Executes XPath query.

```
XML.ExecuteXPathQuery.ExecuteXPath
XmlDocument: ``
XPathQuery: ``
XPathResults=> XPathResults
```

### GetXmlElementAttribute.GetElementAttribute
Gets element attribute.

```
XML.GetXmlElementAttribute.GetElementAttribute
Document: XmlDocument
AttributeName: ``
TextValue=> XmlAttributeValue
```

### SetElementAttribute
Sets element attribute.

```
XML.SetElementAttribute
Document: XmlDocument
AttributeName: ``
AttributeValue: ``
```

### SetElementValue
Sets element value.

```
XML.SetElementValue
Document: XmlDocument
ElementValue: ``
```

### InsertElement
Inserts element.

```
XML.InsertElement
Document: XmlDocument
XPathQuery: ``
Element: ``
```

### RemoveElement
Removes element.

```
XML.RemoveElement
Document: XmlDocument
XPathQuery: ``
```

---

## FTP

### OpenConnection
Opens FTP connection.

```
FTP.OpenConnection
Host: ``
Port: 21
ActiveMode: False
Username: ``
Timeout: 10
Connection=> FTPConnection
```

### ListDirectory
Lists directory contents.

```
FTP.ListDirectory
Connection: FTPConnection
Path: $''''''
Directories=> Directories
Files=> Files
```

### OpenSecureConnection.ConnectWithSftpUsernameAndPassword
Opens SFTP connection.

```
FTP.OpenSecureConnection.ConnectWithSftpUsernameAndPassword
Host: ``
Port: 22
Username: ``
Timeout: 10
SftpConnection=> SftpConnection
```

### CloseConnection
Closes FTP connection.

```
FTP.CloseConnection
Connection: ``
```

### ChangeWorkingDirectory
Changes directory.

```
FTP.ChangeWorkingDirectory
Connection: ``
SetWorkingDirectoryTo: ``
```

### DownloadFiles
Downloads files.

```
FTP.DownloadFiles
Connection: ``
DownloadInto: ``
RemoteFilePaths: ``
TransferType: FTP.FtpTransferType.Auto
IfFileExists: FTP.IfFtpFileExists.Overwrite
```

### DownloadFolders
Downloads folders.

```
FTP.DownloadFolders
Connection: ``
RemotePath: ``
DownloadInto: ``
```

### UploadFiles
Uploads files.

```
FTP.UploadFiles
Connection: ``
Files: ``
RemoteLocation: $''''''
TransferType: FTP.FtpTransferType.Auto
IfFileExists: FTP.IfFtpFileExists.Overwrite
```

### UploadFolders
Uploads folders.

```
FTP.UploadFolders
Connection: ``
Folders: ``
RemoteLocation: ``
```

### DeleteFiles
Deletes files.

```
FTP.DeleteFiles
Connection: ``
Files: ``
```

### RenameFile
Renames file.

```
FTP.RenameFile
Connection: ``
FileToRename: ``
NewFileName: ``
```

### CreateDirectory
Creates directory.

```
FTP.CreateDirectory
Connection: ``
Directory: ``
```

### DeleteDirectory
Deletes directory.

```
FTP.DeleteDirectory
Connection: ``
Directory: ``
```

### InvokeCommand
Invokes FTP command.

```
FTP.InvokeCommand
Connection: ``
Command: ``
ValidReplyCodes: $''''''
ReplyCode=> ReplyCode
ReplyText=> ReplyText
```

### SynchronizeDirectory.SynchronizeDownloadAll
Synchronizes directories.

```
FTP.SynchronizeDirectory.SynchronizeDownloadAll
Connection: ``
LocalFolder: ``
FtpDirectory: $'''/'''
DeleteIfSourceAbsent: False
IncludeSubdirectories: True
TimeDifferenceHours: 0
TimeDifferenceMinutes: 0
TimeDifferenceAhead: True
FilesAdded=> FilesAdded
FilesModified=> FilesModified
FilesDeleted=> FilesDeleted
```

---

## Active Directory

### ConnectToServer.ConnectToServer
Connects to AD.

```
ActiveDirectory.ConnectToServer.ConnectToServer
LdapPath: ``
ParentDirectoryEntry=> ParentDirectoryEntry
```

### CloseConnection
Closes AD connection.

```
ActiveDirectory.CloseConnection
ParentDirectoryEntry: ParentDirectoryEntry
```

### CreateGroup
Creates AD group.

```
ActiveDirectory.CreateGroup
ParentDirectoryEntry: ParentDirectoryEntry
GroupName: ``
Location: $''''''
GroupScope: ActiveDirectory.GroupScope.GlobalScope
GroupType: ActiveDirectory.GroupType.Security
```

### GetGroupInfo
Gets group info.

```
ActiveDirectory.GetGroupInfo
ParentDirectoryEntry: ParentDirectoryEntry
DistinguishedName: ``
GroupInfo=> GroupInfo
```

### GetGroupMembers
Gets group members.

```
ActiveDirectory.GetGroupMembers
ParentDirectoryEntry: ParentDirectoryEntry
DistinguishedName: ``
GroupMembers=> GroupMembers
```

### ModifyGroup.RenameGroup
Renames group.

```
ActiveDirectory.ModifyGroup.RenameGroup
ParentDirectoryEntry: ParentDirectoryEntry
DistinguishedName: ``
NewName: ``
```

### CreateObject
Creates AD object.

```
ActiveDirectory.CreateObject
ParentDirectoryEntry: ParentDirectoryEntry
ObjectType: ActiveDirectory.ObjectType.Computer
ObjectName: ``
```

### DeleteObject
Deletes AD object.

```
ActiveDirectory.DeleteObject
ParentDirectoryEntry: ParentDirectoryEntry
DistinguishedName: ``
```

### MoveObject
Moves AD object.

```
ActiveDirectory.MoveObject
ParentDirectoryEntry: ParentDirectoryEntry
DistinguishedName: ``
MoveToLocation: ``
```

### RenameObject
Renames AD object.

```
ActiveDirectory.RenameObject
ParentDirectoryEntry: ParentDirectoryEntry
DistinguishedName: ``
NewName: ``
```

### CreateUser
Creates AD user.

```
ActiveDirectory.CreateUser
ParentDirectoryEntry: ParentDirectoryEntry
FirstName: ``
Username: ``
Password: ``
PasswordNeverExpires: False
DisabledAccount: False
```

### GetUserInfo
Gets user info.

```
ActiveDirectory.GetUserInfo
ParentDirectoryEntry: ParentDirectoryEntry
DistinguishedName: ``
UserInfo=> UserInfo
```

### ModifyUser.DisableUser
Disables AD user.

```
ActiveDirectory.ModifyUser.DisableUser
ParentDirectoryEntry: ParentDirectoryEntry
DistinguishedName: ``
```

### UnlockUser
Unlocks AD user.

```
ActiveDirectory.UnlockUser
ParentDirectoryEntry: ParentDirectoryEntry
DistinguishedName: ``
```

### UpdateUserInfo
Updates AD user.

```
ActiveDirectory.UpdateUserInfo
ParentDirectoryEntry: ParentDirectoryEntry
DistinguishedName: ``
Country: ActiveDirectory.Countries.None
```

---

## Google Cognitive Services

### AnalyzeSentimentGoogle.AnalyzeSentimentFromFile
Analyzes sentiment from file.

```
GoogleCognitive.AnalyzeSentimentGoogle.AnalyzeSentimentFromFile
APIKey: ``
DocumentType: Cognitive.DocumentType.PlainText
FilePath: ``
Timeout: 30
Response=> JSONResponse
StatusCode=> StatusCode
```

### AnalyzeEntitiesGoogle.AnalyzeEntitiesFromFile
Analyzes entities.

```
GoogleCognitive.AnalyzeEntitiesGoogle.AnalyzeEntitiesFromFile
APIKey: ``
DocumentType: Cognitive.DocumentType.PlainText
FilePath: ``
Timeout: 30
Response=> JSONResponse2
StatusCode=> StatusCode2
```

### AnalyzeSyntaxGoogle.AnalyzeSyntaxFromFile
Analyzes syntax.

```
GoogleCognitive.AnalyzeSyntaxGoogle.AnalyzeSyntaxFromFile
APIKey: ``
DocumentType: Cognitive.DocumentType.PlainText
FilePath: ``
Timeout: 30
Response=> JSONResponse3
StatusCode=> StatusCode3
```

### LabelDetectionGoogle.LabelDetectionFromFile
Detects labels in image.

```
GoogleCognitive.LabelDetectionGoogle.LabelDetectionFromFile
APIKey: ``
ImageFile: ``
Timeout: 30
Response=> JSONResponse4
StatusCode=> StatusCode4
```

### LandmarkDetectionGoogle.LandmarkDetectionFromFile
Detects landmarks.

```
GoogleCognitive.LandmarkDetectionGoogle.LandmarkDetectionFromFile
APIKey: ``
ImageFile: ``
Timeout: 30
Response=> JSONResponse5
StatusCode=> StatusCode5
```

### TextDetectionGoogle.TextDetectionFromFile
Detects text in image.

```
GoogleCognitive.TextDetectionGoogle.TextDetectionFromFile
APIKey: ``
ImageFile: ``
Timeout: 30
Response=> JSONResponse6
StatusCode=> StatusCode6
```

### LogoDetectionGoogle.LogoDetectionFromFile
Detects logos.

```
GoogleCognitive.LogoDetectionGoogle.LogoDetectionFromFile
APIKey: ``
ImageFile: ``
Timeout: 30
Response=> JSONResponse7
StatusCode=> StatusCode7
```

### ImagePropertiesDetectionGoogle.ImagePropertiesDetectionFromFile
Detects image properties.

```
GoogleCognitive.ImagePropertiesDetectionGoogle.ImagePropertiesDetectionFromFile
APIKey: ``
ImageFile: ``
Timeout: 30
Response=> JSONResponse8
StatusCode=> StatusCode8
```

### SafeSearchDetectionGoogle.SafeSearchDetectionFromFile
Detects safe search.

```
GoogleCognitive.SafeSearchDetectionGoogle.SafeSearchDetectionFromFile
APIKey: ``
ImageFile: ``
Timeout: 30
Response=> JSONResponse9
StatusCode=> StatusCode9
```

---

## IBM Cognitive Services

### ConvertDocumentIBM.ConvertToAnswerUnits
Converts document.

```
IBMCognitive.ConvertDocumentIBM.ConvertToAnswerUnits
Username: ``
Password: ``
VersionDate: ``
FilePath: ``
MimeType: Cognitive.MimeType.TextHtml
Timeout: 30
Response=> JSONResponse10
StatusCode=> StatusCode10
```

### TranslateIBM.TranslateWithModelId
Translates text.

```
IBMCognitive.TranslateIBM.TranslateWithModelId
ApiKey: ``
VersionDate: ``
Location: Cognitive.LanguageTranslatorServiceLocation.UsEast
InstanceId: ``
ModelId: ``
Text: ``
Timeout: 30
Response=> JSONResponse11
StatusCode=> StatusCode11
```

### IdentifyLanguageIBM
Identifies language.

```
IBMCognitive.IdentifyLanguageIBM
ApiKey: ``
VersionDate: ``
Location: Cognitive.LanguageTranslatorServiceLocation.UsEast
InstanceId: ``
Text: ``
ContentType: $'''text/plain'''
Timeout: 30
Response=> JSONResponse12
StatusCode=> StatusCode12
```

### AnalyzeToneIBM.AnalyzeFromText
Analyzes tone.

```
IBMCognitive.AnalyzeToneIBM.AnalyzeFromText
ApiKey: ``
VersionDate: ``
Location: Cognitive.ToneAnalyzerServiceLocation.UsEast
InstanceId: ``
Text: ``
ContentType: Cognitive.ContentType.TextPlain
Timeout: 30
Response=> JSONResponse13
StatusCode=> StatusCode13
```

### ClassifyImageIBM.ClassifyImageFromFile
Classifies image.

```
IBMCognitive.ClassifyImageIBM.ClassifyImageFromFile
ApiKey: ``
VersionDate: ``
Location: Cognitive.ImageClassificationServiceLocation.UsSouth
InstanceId: ``
ImageFile: ``
Owners: $'''me'''
ClassifierIds: $'''default'''
Timeout: 30
Response=> JSONResponse14
StatusCode=> StatusCode14
```

---

## Microsoft Cognitive Services

### SpellCheckMicrosoft
Checks spelling.

```
MicrosoftCognitive.SpellCheckMicrosoft
SubscriptionKey: ``
Text: ``
Timeout: 30
Response=> JSONResponse15
StatusCode=> StatusCode15
```

### AnalyzeImageMicrosoft.AnalyzeImageFromFile
Analyzes image.

```
MicrosoftCognitive.AnalyzeImageMicrosoft.AnalyzeImageFromFile
ServerLocation: Cognitive.MicrosoftServerLocation.WestUS
SubscriptionKey: ``
ImageFile: ``
Timeout: 30
Response=> JSONResponse16
StatusCode=> StatusCode16
```

### DescribeImageMicrosoft.DescribeImageFromFile
Describes image.

```
MicrosoftCognitive.DescribeImageMicrosoft.DescribeImageFromFile
ServerLocation: Cognitive.MicrosoftServerLocation.WestUS
SubscriptionKey: ``
ImageFile: ``
Timeout: 30
Response=> JSONResponse17
StatusCode=> StatusCode17
```

### OCRMicrosoft.OCRFromFile
Performs OCR.

```
MicrosoftCognitive.OCRMicrosoft.OCRFromFile
ServerLocation: Cognitive.MicrosoftServerLocation.WestUS
SubscriptionKey: ``
ImageFile: ``
Timeout: 30
Response=> JSONResponse18
StatusCode=> StatusCode18
```

### TagImageMicrosoft.TagImageFromFile
Tags image.

```
MicrosoftCognitive.TagImageMicrosoft.TagImageFromFile
ServerLocation: Cognitive.MicrosoftServerLocation.WestUS
SubscriptionKey: ``
ImageFile: ``
Timeout: 30
Response=> JSONResponse19
StatusCode=> StatusCode19
```

---

## SAP

### AttachToRunning.AttachToRunningSapByWindowTitle
Attaches to running SAP.

```
SAP.AttachToRunning.AttachToRunningSapByWindowTitle
WindowTitle: ``
SapInstance=> SapInstance
```

### SapLogin.SapLogInOptionTerminate
Logs into SAP.

```
SAP.SapLogin.SapLogInOptionTerminate
Description: ``
Client: ``
Username: ``
Password: ``
Language: ``
SapInstance=> SapInstance2
CurrentSapLoginTerminated=> CurrentSapLoginTerminated
```

### CreateNewSession
Creates new SAP session.

```
SAP.CreateNewSession
SapInstance: ``
SapInstanceOutput=> SapInstance3
```

### SelectNavigationBarItem
Selects navigation bar item.

```
SAP.SelectNavigationBarItem
SapInstance: ``
ItemName: ``
```

### SapSelectMenuItem
Selects menu item.

```
SAP.SapSelectMenuItem
SapInstance: ``
MenuItemName: ``
```

### StartTransaction
Starts SAP transaction.

```
SAP.StartTransaction
SapInstance: ``
TransactionCode: ``
```

### EndTransaction
Ends SAP transaction.

```
SAP.EndTransaction
SapInstance: ``
```

### CloseSapConnection
Closes SAP connection.

```
SAP.CloseSapConnection
SapInstance: ``
CloseSapLogonOnLastConnection: True
```

### ClickSapGuiElement.BasicElementSelected
Clicks SAP element.

```
SAP.ClickSapGuiElement.BasicElementSelected
SapInstance: ``
ElementId: ``
```

### GetSapElementDetail
Gets SAP element detail.

```
SAP.GetSapElementDetail
SapInstance: ``
ElementId: ``
AttributeName: $'''Own Text'''
AttributeValue=> SAPAttributeValue
```

### PopulateTextField
Enters text in SAP field.

```
SAP.PopulateTextField
SapInstance: ``
ElementId: ``
TextValue: ``
PopulateTextFieldMode: SAP.PopulateTextFieldMode.Replace
```

---

## Testing

### Assert
Asserts a value.

```
Testing.Assert
ValueToAssert: ``
```

---

## External / Cloud

### InvokeCloudConnector
Invokes cloud connector.

```
External.InvokeCloudConnector
Connection: ''
ConnectorId: '/providers/Microsoft.PowerApps/apis/shared_commondataserviceforapps'
OperationId: 'PredictV2'
@'item/requestv2/prompt': ``
@PredictV2Response=> PredictV2Response
@'responsev2/predictionOutput/text'=> PredictV2TextResponse
```

### RetrieveEnvironmentVariable
Gets environment variable from flow.

```
External.RetrieveEnvironmentVariable
EnvironmentVariableSchemaName: ''
@@PowerAutomateSecretVariables_CredentialName: ''
@@'InputSummaryValue:CREDENTIALID': ''
```

### GetCredential
Gets credential from Power Automate.

```
PowerAutomateSecretVariables.GetCredential
CredentialId: ``
Timeout: 0
Credential=> Credential
```

---

## More Actions Coming Soon
