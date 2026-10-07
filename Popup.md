Popup is a [frame](https://warcraft.wiki.gg/wiki/UIOBJECT_Frame) class which inherits from [Group](Group) and provides taint-free static popups, styled like the native `StaticPopup` dialogs. Multiple popups may be displayed at once and are automatically stacked below one another, including native popups.

### Input Table
Popups are generated from a table of options, mirroring the native `StaticPopupDialogs` API. Recognized keys:

|Key|Description|
|:--|:--|
| id | An optional identifier. Prevents the same popup from being shown twice. |
| text | The main text. |
| button1, button2 | The text of the **accept** and **cancel** buttons (e.g. `OKAY`, `CANCEL`). |
| editBox | Pre-fills an [BoxEdit](Box) with this value. `OnAccept` will receive the edited text. |
| money, moneyInput | Enables a gold/copper input field, pre-filled with the given amount (in copper). |
| icon | An icon, by file path or atlas, displayed to the left of the text. |
| showAlert, showAlertGear | Uses the default alert icons. |
| exclusive | Closes all other active popups. |
| cancels | Closes the popup with the given `id`, if any. |
| whileDead | If false, the popup is not shown while the player is dead. |
| interruptCinematic | If true, the popup is shown even during cinematics. |
| open, close | Sound files played on open/close. |
| hideOnEscape | If false, pressing `Escape` does not close the popup. |
| OnAccept, OnCancel | Handlers fired when the popup is accepted, or closed (with a reason: `closed`, `dead`, `cinematic`, `duplicate`, `overflow`, `override`). |

### Class Methods
|Name|Description|
|:--|:--|
| Popup:New (input) | Generates and shows a new popup. Returns it, or nil if it was rejected (see input table). |
| Popup:Toggle (input) | Closes the active popup with the same `id`, if any, otherwise generates a new one. |
| Popup:Cancel (id) | Closes the active popup with the given `id`, if any. |
| Popup:GetActive (id) | Returns the active popup with the given `id`, if any. |
| Popup:IterateActive | Returns an iterator over all active popups. |
| Popup:External (url) | Shows a popup displaying `url`, as done when visiting a non-whitelisted website. |

### Calls
|Name|Description|
|:--|:--|
| OnAccept (value) | Fired when the popup is accepted. Passes the editbox text or the money amount, if any. |
| OnCancel (reason) | Fired when the popup is closed, with a reason string. |
| OnUpdate | Fired when the popup should close after a child interaction (inherited from [Group](Group)). |

### Example
````lua
LibStub('Sushi-3.2').Popup:New {
  id = 'my-addon-confirm',
  text = 'Are you sure you want to do this?',
  button1 = OKAY, button2 = CANCEL,
  OnAccept = function() print('Confirmed.') end,
  OnCancel = function(popup, reason) print('Cancelled:', reason) end,
}
````
