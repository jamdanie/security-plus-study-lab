# Anki cards

These seventeen public sets contain original questions. Each has three notes with choices, a reasoning cue, the answer, and explanations. They are separate from the private class/textbook deck.

## Choose a topic

| Topic | Card file | Related exercise |
|---|---|---|
| Hashing | [Download source](hashing.txt) | [File hashing](../labs/01-file-hashing/README.md) |
| Identity and access | [Download source](identity-and-access.txt) | [Access review](../labs/02-access-review/README.md) |
| Network rules | [Download source](network-segmentation.txt) | [Firewall review](../labs/04-firewall-rule-review/README.md) |
| Log interpretation | [Download source](sign-in-log-review.txt) | [Sign-in evidence](../labs/05-sign-in-log-review/README.md) |
| Cryptography | [Download source](cryptography-choices.txt) | [Choose a control](../labs/06-choose-cryptographic-controls/README.md) |
| Baselines | [Download source](secure-baselines.txt) | [Configuration drift](../labs/07-configuration-drift/README.md) |
| Recovery | [Download source](backup-and-recovery.txt) | [Recovery objectives](../labs/08-recovery-objectives/README.md) |
| Visual tools | [Download source](visual-tools.txt) | [CyberChef](../labs/20-cyberchef-basics/README.md), [Wireshark](../labs/21-wireshark-display/README.md) |
| Operations missions | [Download source](operations-missions.txt) | [Rack inventory](../labs/22-rack-inventory/README.md), [change rehearsal](../labs/23-change-rehearsal/README.md) |
| Data center decisions | [Download source](data-center-decisions.txt) | [Service dependency](../labs/24-service-dependencies/README.md), [timeline](../labs/26-event-timeline/README.md), [recovery](../labs/27-recovery-validation/README.md) |
| Availability and access | [Download source](availability-and-access.txt) | [Reflection](../labs/28-reflection-evidence/README.md), [visitor access](../labs/29-visitor-access/README.md), [tabletop](../labs/30-availability-tabletop/README.md) |
| Permissions and data | [Download source](permissions-and-data.txt) | [Temporary grants](../labs/31-temporary-access/README.md), [backup exposure](../labs/32-backup-exposure/README.md), [data handling](../labs/33-data-handling/README.md) |
| Rack readiness | [Download source](rack-readiness.txt) | [Hardening](../labs/34-server-hardening/README.md), [patch validation](../labs/35-patch-validation/README.md), [alert tradeoffs](../labs/36-alert-tradeoffs/README.md) |
| Layers and exceptions | [Download source](layers-and-exceptions.txt) | [Layered controls](../labs/37-layered-controls/README.md), [exception review](../labs/38-exception-review/README.md) |
| Power and dependencies | [Download source](power-and-dependencies.txt) | [Interactive challenge](../tools/rack-power/README.md), [paper exercise](../labs/51-power-failure/README.md) |
| Malware evidence | [Download source](malware-evidence.txt) | [Reveal game](../resources/malware-evidence-game.md), [case records](../labs/52-malware-evidence/README.md) |
| Recovery sites | [Download source](recovery-sites.txt) | [Site-selection game](../resources/recovery-site-game.md), [candidate exercise](../labs/53-recovery-site-selection/README.md) |

## Import the cards

1. Open a card file above on GitHub and use Download raw file to save it.
2. In Anki desktop, choose File > Import and select the saved file.
3. Choose the Basic note type and a deck of your choice.
4. Use Tab as the field separator. Map column 1 to Front, column 2 to Back, and column 3 to Tags.
5. Enable Allow HTML in fields so the line breaks display correctly.
6. Check the preview before importing. It should show three notes.

These cards are separate from private textbook review decks. Please contribute original questions or material you have permission to share.

[Anki text import documentation](https://docs.ankiweb.net/importing/text-files.html)

## Existing decks and navigation

[Using an existing deck](using-your-existing-decks.md) · [Personal deck review](deck-review.md) · [Full contents](../study/contents.md)

## Check before contributing

Run `python scripts/check_study_content.py` from the repository root. It checks all public text sets for three nonempty tab-separated fields per note, three notes per file, duplicate fronts within a file, and complete card-file links in this directory.

This is an import-structure check. It does not verify technical correctness, rendering inside Anki, or the quality of each explanation. Preview the import and review the answers too. [Maintainer checks](../study/maintaining-content.md)
