DeskLink 13.4.10 for Windows

Update the Hub first and then the PC that starts the job.

- In Transcriptions, turn on **Separate speakers**. Start with **Standard · Sherpa + TitaNet**. Choose **Auto count** or set the number of voices. For a two-person conversation, select **2 speakers**.
- Standard runs locally on the CPU. DeskLink downloads and verifies two public files totaling 47.2 MB on first use on the processing PC. Standard needs no Hugging Face token. If the Python package is missing, use Python setup on that PC.
- **Advanced · pyannote** uses your existing Community-1 files. If a speaker engine fails or stops responding, DeskLink tries the available alternative. You can choose **Skip speakers** during a local speaker pass.
- DeskLink checkpoints the transcript before speaker identification when Save transcript is selected. Speaker failures allow the plain transcript and requested summary to continue. Long Standard runs save progress by section. Word boundaries are approximate, especially for overlapping voices.
- Includes the 13.4.9 Hub and mail fixes and restores the Windows reader for forwarded Hebrew Zoom invitations, Paste invitation and Import .ics.

The Windows downloads are unsigned. SHA256SUMS.txt covers both executables.
