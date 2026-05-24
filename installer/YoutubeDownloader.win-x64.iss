#define MyAppName "YoutubeDownloader"
#define MyAppExeName "YoutubeDownloader.exe"
#define MyPublishDir AddBackslash(SourcePath) + "..\\YoutubeDownloader\\bin\\Release\\net10.0\\win-x64\\publish\\"
#define MyAppExePath MyPublishDir + MyAppExeName

#ifnexist MyAppExePath
  #error "Publish output not found. Run: dotnet publish .\\YoutubeDownloader\\YoutubeDownloader.csproj -c Release -r win-x64 --self-contained true"
#endif

#define MyAppVersion GetVersionNumbersString(MyAppExePath)

[Setup]
AppId={{D8F90C72-A53A-4F49-90A0-491C9A4C4071}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
DefaultDirName={autopf}\{#MyAppName}
DisableProgramGroupPage=yes
LicenseFile=..\License.txt
OutputDir=..\artifacts\installer
OutputBaseFilename=YoutubeDownloader-win-x64-setup
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
SetupIconFile=..\favicon.ico
UninstallDisplayIcon={app}\{#MyAppExeName}

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional icons:"; Flags: unchecked

[Files]
Source: "{#MyPublishDir}*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch {#MyAppName}"; Flags: nowait postinstall skipifsilent