Dropdown is a [frame](https://warcraft.wiki.gg/wiki/UIOBJECT_Frame) class which inherits from [Group](Group) and implements taint-free dropdown menus. It does **not** use the `UIDropDownMenu` API, hence it is safe to use in secure contexts.

It is normally not created directly: [DropChoice](Choice) and [DropButton](DropButton):`SetSublevel` generate them for you. Each open dropdown is a pooled instance, closed automatically by mouse-out, clicking elsewhere, or pressing `Escape`.

### Methods
|Name|Description|
|:--|:--|
| SetChildren (children) | Accepts either an `OnChildren` handler, or a list of lines (tables) which are added automatically. |
| Add (line) | Adds a line to the menu. If `line` is a table with `text`, it generates a [DropButton](DropButton) using it. If it is a list of tables without `text`, a nested submenu is generated. |
| Toggle (parent) | Class method: opens a dropdown anchored to `parent`, or closes the current one if it belongs to `parent`. Returns the new [Dropdown](Dropdown). |
| Clear | Class method: closes and releases the current dropdown, if any. |

### Line Tables
Lines may be provided as tables, mirroring the native `UIDropDownMenu` options. See [DropButton](DropButton) for the list of supported keys.

### Example
````lua
local dropdown = LibStub('Sushi-3.2').Dropdown:Toggle(anchor)
dropdown:SetChildren {
  {text = 'Salmon',  value = 'salmon',  func = function() print('Delicious.') end},
  {text = 'Grouper', value = 'grouper', func = function() print('Acceptable.') end},
  {text = 'Sides', menuTable = {
    {text = 'Rice',   value = 'rice',   func = function() print('Rice it is.') end},
    {text = 'Noodles', value = 'noodle', func = function() print('Slurp.') end},
  }},
}
````
