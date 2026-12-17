DeskLink 13.4.9 for Windows

Update the Hub first, then every PC that uses it.

- The Hub stays online while it works. Requests no longer run on the connection that keeps the Hub online, so a slow drive, a large folder or a slow reply cannot make other PCs see the Hub as offline.
- After a network error the Hub reconnects within 3 seconds instead of waiting up to 2 minutes. A lost reply affects only that request.
- Emails on the Hub have their own worker and no longer wait behind photo, file and storage requests.
- A mailbox import from another PC keeps up to three 256 KiB packets on the way at once. The Hub still saves them strictly in order and asks again for a packet that arrives early. A Hub that is not yet updated receives one packet at a time, as before.
- The Hub records failed connections, long gaps and slow requests in %LOCALAPPDATA%\FolderHue\Logs\hub-connection.log. The log holds times, operation names and error texts only.
- Recordings now lists Camtasia Recorder files (.trec) next to MP4, AVI and the other video types.
- Remote screen: a large change, such as closing a window, now appears in one step instead of in bands.

13.4.9 is built on 13.4.7. It does not include the 13.4.8 meeting reader changes (forwarded Hebrew Zoom invitations, Paste invitation and Import .ics).

The Windows packages are unsigned. SHA256SUMS.txt covers both downloads.
