DropButton is a [checkbutton](https://warcraft.wiki.gg/wiki/UIOBJECT_CheckButton) class which inherits from [Clickable](Clickable) and implements a single line of a [Dropdown](Dropdown) menu, styled after the native `UIDropDownMenuButtonTemplate`. It supports icons, check marks (including radio mode), tooltips and an expand arrow for submenus.

### Methods
|Name|Description|
|:--|:--|
| SetText (text) | Sets the line's text. Aliased by `SetLabel`. |
| GetText | Returns the line's text. Aliased by `GetLabel`. |
| SetIcon (icon) | Sets an icon, by file path or atlas. |
| GetIcon | Returns the line's current icon. |
| SetCheckable (checkable [,radio]) | Shows/hides the check mark, optionally in radio mode. |
| IsCheckable | Returns whether the line is checkable, and whether it uses radio mode. |
| SetSublevel (children) | Creates a [Dropdown](Dropdown) submenu, opened to the right of the line. `children` is a function or list of lines. |
| SetFletched (arrow) | Shows/hides the expand arrow. |
| IsFletched | Returns whether the arrow is displayed. |

### Info Table
`DropButton` may be constructed from a table of options (as passed by `Dropdown:Add`). Recognized keys, mirroring the native `UIDropDownMenu` API: `text`, `value`, `icon`, `checked`, `notCheckable`, `isNotRadio`, `isTitle`, `disabled`, `hasArrow`, `menuTable`, `fontObject`, `func`, `tooltipTitle`, `tooltipText`.

### Example
````lua
local line = LibStub('Sushi-3.2').DropButton(parent, {
  text = 'Salmon',
  icon = 'Interface\\Icons\\INV_Misc_Food_01',
  checked = true,
  func = function(line, value)
    print('Salmon ordered!')
  end
})
````
