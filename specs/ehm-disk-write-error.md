# EHM's "Unable to write data to disk" error

*Version 1.0, 27 December 2026. Worked out on EHM 1.5.0 (build 1669120). The error works the same way in every database.*

This page explains the error box titled **Disk Space Error**, whose first line is "Unable to write data to disk", and its close relative **Disk I/O Error**, "Unable to access data from disk". It covers what they mean, what can cause them and how to check each cause. It is worked out from the game itself, not from official documentation, and the developer has not confirmed it.

## How to read this

Every statement about the game carries one label.

| Label | Meaning |
|---|---|
| **Tested** | We checked it on a real install. |
| **From the game's code** | Read from the game's program logic. It has not been separately confirmed in game. |
| **Not known** | We could not settle it. Where we have a reading, it is given as our reading, not a fact. |

## 1. The short version

- **The box usually isn't about free space.** It appears when EHM can't open or write one of its history files. The game doesn't work out why; it only knows the file couldn't be used. **From the game's code.**
- **The files are on your Windows drive, not in your User Data Folder.** They are in **%LOCALAPPDATA%\Sports Interactive\EHM\Temporary**, normally on C:. **From the game's code; tested.**
- **They are not your saved games.** They are working copies the game uses while a save is open. **From the game's code; tested.**
- **The likeliest cause is another program:** antivirus, a backup or sync tool, or a second copy of EHM. **Not known, our reading.**
- **If your User Data Folder is the top of a drive, such as D:\,** move it to a folder such as D:\EHM Data. Section 4 says what we know about that case and what we don't.

## 2. What the error means

- **What the files hold.** League and cup history, injuries, bans, awards, records, and player and staff history. **From the game's code.**
- **When the game uses them.** It adds to them as days pass: injuries, signings, awards, cup results and season ends. So the box can appear while you continue the game. **From the game's code.**
- **Why it is easily upset.** For each new entry the game opens the file, writes and closes it again. To add to a file that already has entries, it needs that file to itself. It tries once and doesn't retry. **From the game's code.**

**The two boxes point to different moments:**

| Box | What failed | What it suggests |
|---|---|---|
| **Disk Space Error** | Most often, reopening a history file that already existed | The file is in use, has been removed, or Windows refuses access |
| **Disk I/O Error** | Can be the first entry in a history file, where the game creates the file if it is missing | Windows refuses to let EHM create or write files in that folder |

What each box means is **From the game's code**. What it suggests is our reading.

## 3. What is proven and what is our reading

| Possible cause | What is proven | What is our reading |
|---|---|---|
| Another program has the file open | The game can't reopen a file that another program is using, and shows this box. **From the game's code.** | Antivirus, backup and sync tools are the likeliest programs. |
| The file was removed during play | A missing file shows this box, and closing a save clears the folder. **From the game's code; tested** for the clearing. | A second copy of EHM, a cleaning tool or antivirus quarantine could remove it. |
| Windows or antivirus blocks EHM | Refused access shows one of the two boxes. **From the game's code.** | How often this happens. |
| The Windows drive is full | A failed write shows the **Disk Space Error** box. The game doesn't check free space first. **From the game's code.** | A full drive may often lose an entry without any box. |
| The folder or a file is read-only | Refused access shows one of the two boxes. **From the game's code.** | It can happen after files are copied or restored from elsewhere. |
| The User Data Folder is the top of a drive | The history files are not in that folder. **From the game's code; tested** with that folder on another drive. | See section 4. |
| Documents is synced by OneDrive or another cloud service | The history files are not in Documents. **From the game's code; tested.** | See section 5. |

We have not made the error happen on purpose, so none of these causes has been seen producing it.

## 4. The User Data Folder is the top of a drive

This is the case where the folder is set to a drive itself, such as **D:\**, not to a folder on it.

- **What the folder is for.** The game keeps your saves, databases, tactics, skins and printouts in folders inside it. At the top of a drive, those folders end up loose among everything else there. **From the game's code.**
- **What we know.** The history files behind this error are kept elsewhere, whatever the User Data Folder is set to. We found no link from this setting to the error box. **From the game's code.**
- **What we don't know.** We have not tested a drive's top level. Windows can apply stricter rules there than in an ordinary folder, which could stop EHM creating its folders or saves. **Not known, our reading.**

**How to check:** open EHM's preferences and look at the user folder. If it is only a drive letter, this is your case.

**The fix:**

- Create an ordinary folder, for example **D:\EHM Data**, and select it as the user folder in EHM's preferences.
- With EHM closed, move the game's own folders, such as **games**, **databases** and **tactics**, from the top of the drive into the new one. Otherwise your saves stay in the old place. **Not known, our reading:** we have not tested the move.
- If the error comes back, the cause is one of those in sections 5 to 7.

## 5. OneDrive or a cloud-synced Documents folder

By default the User Data Folder is inside Documents, and OneDrive can sync Documents. That can affect your saves, but the history files are not there. **From the game's code.** So a synced Documents folder is unlikely to cause this box by itself. A sync or backup tool set to cover your whole Windows profile could cause it. **Not known, our reading.**

**How to check:**

- In File Explorer, right-click **Documents**, choose **Properties** and look at the location. If the path contains **OneDrive**, the folder is synced.
- For any other sync or backup tool, see whether its list of folders includes **AppData** or your whole user folder.

**What to try:** pause syncing and play on for a while. If the error stops, exclude the **Temporary** folder from that tool. To keep saves out of the sync as well, use a User Data Folder outside Documents.

## 6. Antivirus or Controlled Folder Access

Antivirus programs often scan a file just after it is written, which is when the game may want it back. They can also block a program they don't recognise. **Not known, our reading.**

Controlled Folder Access is a Windows setting that stops unknown programs changing protected folders. By default it covers Documents, not the folder with the history files. It is more likely to block saving than to cause this box, unless you added more folders to it.

**How to check:**

- Open **Windows Security**, then **Virus & threat protection**, then **Protection history**. Look for an entry that names **ehm.exe**.
- On the same page, open **Ransomware protection** and see whether **Controlled folder access** is on.
- With another antivirus, look in its own history or quarantine list.

**What to try:** if EHM was blocked by Controlled Folder Access, use **Allow an app through Controlled folder access** and add **ehm.exe**. For antivirus, add an exclusion for the **Temporary** folder only.

## 7. A full or read-only drive

**A full drive.** The drive that matters is the one with Windows on it, even if your saves are elsewhere. Opening a save unpacks its history files there, about 1 GB for one large save. **Tested.** EHM's own low-space warning looks at the User Data Folder's drive instead. **From the game's code.**

- **How to check:** open **This PC** and look at the free space on C:.
- **What to try:** free up a few GB, then load your save again.

**A read-only folder or file.**

- **How to check:** paste **%LOCALAPPDATA%\Sports Interactive\EHM\Temporary** into File Explorer's address bar and create an empty text file there. If Windows refuses, your account can't write to the folder. Delete the test file afterwards.
- Right-click any file ending in **.tmp** and choose **Properties**. **Read-only** should not be ticked. The box for a whole folder often looks filled in, and that is normal.
- **What to try:** untick **Read-only** on the files. If you can't write to the folder at all, your Windows account needs permission for it.

## 8. A quick order to try

- **First:** close EHM. In Task Manager, make sure no second **ehm.exe** is still running.
- **Second:** check the free space on C:.
- **Third:** with EHM closed, delete the files ending in **.tmp** in the **Temporary** folder. Leave the **.cfg** files, which hold EHM's settings. Loading a save puts its history files back. **From the game's code.**
- **Fourth:** look for a blocked **ehm.exe** in your antivirus history.
- **Fifth:** load your last save from before the error. The entry the game was writing when the box appeared was probably not kept. **Not known, our reading.**

## 9. What is still open

- Which program holds or removes the file in a real case.
- Whether a User Data Folder at the top of a drive ever leads to this box.
- How often a full drive loses an entry without showing any box.

## What this page doesn't cover

- **How any of this was found,** beyond the labels.
- **The rest of the text in the two error boxes.**
