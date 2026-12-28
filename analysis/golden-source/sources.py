"""sources.py DIR : which public names of Windows event sources stand in the values. Prints names of its own list only."""
import sys, glob, numpy as np
D = sys.argv[1]
L = """AppReadiness SettingSync AppLocker AppHost AppModel-Runtime AppModel-State AppXDeployment AppXDeployment-Server AppxPackagingOM Application-Experience Application-Server ApplicabilityEngine
Audio Authentication AuthenticationProvider All-User-Install-Agent BackgroundTaskInfrastructure BackgroundTransfer Backup Base-Filtering-Engine Biometrics BitLocker-API BitLocker-DrivePreparationTool Bits-Client Bluetooth-MTPEnum BranchCache BranchCacheSMB
CAPI2 CertificateServicesClient CertificateServicesClient-Lifecycle-User CertificateServicesClient-Lifecycle-System CertificateServicesClient-AutoEnrollment ClearTypeTextTuner CloudStore CodeIntegrity Compat-Appraiser Containers-Wcifs Containers-Wcnfs CoreApplication CoreSystem-SmsRouter CorruptedFileRecovery-Client Crypto-DPAPI Crypto-NCrypt Crypto-RNG
DAL-Provider DateTimeControlPanel DeviceAssociationService DeviceGuard DeviceManagement-Enterprise-Diagnostics-Provider DeviceSetupManager DeviceSync DeviceUx Devices-Background Dhcp-Client Dhcpv6-Client DHCPv6-Client Diagnosis-DPS Diagnosis-PCW Diagnosis-PLA Diagnosis-Scheduled Diagnosis-Scripted Diagnosis-ScriptedDiagnosticsProvider Diagnostics-Networking Diagnostics-Performance DiskDiagnostic DisplayColorCalibration DistributedCOM DNS-Client DriverFrameworks-UserMode DxgKrnl
EapHost EapMethods-RasChap EDP-Application-Learning EnhancedStorage-EhStorTcgDrv EventCollector Eventlog EventLog-WMIProvider Fault-Tolerant-Heap FileHistory-Core FilterManager FMS Folder-Redirection Forwarding GenericRoaming GroupPolicy
Hello-Face HelloForBusiness Help HomeGroup HotspotAuth HttpService Hyper-V-Guest-Drivers Hyper-V-Hypervisor IdCtrls IKE International International-RegionalOptionsControlPanel Iphlpsvc IME-Broker
Kernel-ApphelpCache Kernel-Boot Kernel-EventTracing Kernel-General Kernel-IO Kernel-PnP Kernel-Power Kernel-Processor-Power Kernel-ShimEngine Kernel-StoreMgr Kernel-Tm Kernel-WDI Kernel-WHEA Known-Folders KdsSvc
LanguagePackSetup LiveId LSA ManagementAgent MemoryDiagnostics-Results MSPaint MUI Mprddm NCSI NDIS NdisImPlatform NetworkLocationWizard NetworkProfile NetworkProvider NlaSvc Ntfs NTLM NWiFi OfflineFiles OneBackup OOBE-Machine-DUI
PackageStateRoaming ParentalControls Partition PerceptionRuntime PersistentMemory-Nvdimm PowerShell PrintBRM PrintService Program-Compatibility-Assistant Provisioning-Diagnostics-Provider Proximity-Common PushNotifications-Platform ReadyBoost ReadyBoostDriver Remotefs-Rdbss RemoteApp RemoteAssistance RemoteDesktopServices-RdpCoreTS Resource-Exhaustion-Detector Resource-Exhaustion-Resolver ResourcePublication RestartManager RetailDemo
Security-Audit-Configuration-Client Security-Auditing Security-Netlogon Security-SPP Security-SPP-UX Security-UserConsentVerifier Servicing Shell-Core ShellCommon-StartLayoutPopulation SMBClient SmartCard-Audit SmartScreen SmbClient SMBServer SMBWitnessClient StateRepository Storage-ClassPnP Storage-Storport StorageManagement StorageSpaces-Driver StorDiag Store Subsys-SMSS Sysprep
TaskScheduler TCPIP TerminalServices-LocalSessionManager TerminalServices-PnPDevices TerminalServices-RemoteConnectionManager Time-Service Troubleshooting-Recommended TWinUI TZSync TZUtil UAC UAC-FileVirtualization UniversalTelemetryClient UpdateOrchestrator UserPnp UserModePowerService VDRVROOT VerifyHardwareSecurity VHDMP Volume VolumeSnapshot-Driver
Wcmsvc WebAuthN WER-Diag WFP Win32k WindowsBackup WindowsSystemAssessmentTool WindowsUIImmersive WindowsUpdateClient Winlogon WinINet-Config Wininit WinNat Winsock-WS2HELP WinRM WLAN-AutoConfig WMI WMI-Activity WMPNSS-Service Wordpad WorkFolders WPD-MTPClassDriver WWAN-SVC-Events""".split()
PRE = np.array([ord(c) for c in "Microsoft-Windows-"], "f8"); M = 9
def rms(a, b): d = a-b; d = d-np.clip(d.mean(-1, keepdims=True), -6, 6); return np.sqrt((d*d).mean(-1))
def run(turn=False):
    N = {n: 0 for n in L}; best = {n: 9. for n in L}; tot = none = 0; T = np.array([[ord(c) for c in (n+"\0"*M)[:M]] for n in L], "f8"); full = [np.array([ord(c) for c in n], "f8") for n in L]
    for f in sorted(glob.glob(D+"/f_*.npz")):
        v = np.nan_to_num(np.load(f)["v"], nan=300.); v = v[::-1] if turn else v
        for par in (0, 1):
            u = v[par::2]; n = len(u)-70
            if n < 10: continue
            W = np.lib.stride_tricks.sliding_window_view(u, len(PRE))[:n]; e = rms(W, PRE[None]); k = np.flatnonzero(e < 4)
            for i in k:
                if e[i] > e[max(0, i-5):i+6].min(): continue
                tot += 1; q = u[i+len(PRE):i+len(PRE)+60]; off = np.clip((W[i]-PRE).mean(), -6, 6); s = np.array([np.sqrt(((np.r_[q[:max(M, len(t))]]-off-np.r_[t, np.zeros(max(0, M-len(t)))])**2).mean()) for t in full]); o = s.argsort()
                if s[o[0]] < 4 and s[[j for j in o if L[j][:6] != L[o[0]][:6]][0]] > 2*s[o[0]]: N[L[o[0]]] += 1; best[L[o[0]]] = min(best[L[o[0]]], s[o[0]])
                else: none += 1
    return tot, none, N, best
if __name__ == "__main__":
    for t in (False, True):
        a, b, N, B = run(t); print("%s: places with the first part %d, of them with no clear name of the list %d" % ("BACKWARDS (control)" if t else "as read", a, b))
        for n in sorted(N, key=lambda q: -N[q]):
            if N[n]: print("   Microsoft-Windows-%-40s %4d places, best rms %.2f" % (n, N[n], B[n]))
