FauxScroll is a [frame](https://warcraft.wiki.gg/wiki/UIOBJECT_Frame) class which inherits from [Group](Group) and adds a scroll bar using the native `FauxScrollFrameTemplate`. It is designed for layouts with a fixed number of displayed rows and a potentially larger total number of entries.

Unlike [Group](Group), only the currently visible entries should be added to the layout, and re-added as the user scrolls.

### Methods
|Name|Description|
|:--|:--|
| SetNumEntries (num) | Sets the total number of entries (used to update the scroll bar). |
| NumEntries | Returns the total number of entries. |
| SetMaxDisplayed (max) | Sets how many entries are visible at once. |
| GetMaxDisplayed | Returns the number of visible entries. |
| SetEntrySize (height) | Sets the height of each entry, in pixels. |
| GetEntrySize | Returns the entry height. |
| First | Returns the index of the first visible entry. |
| Last | Returns the index of the last visible entry. |
| GetOffset | Returns the current scroll offset. |

### Calls
|Name|Description|
|:--|:--|
| OnResize | Fired whenever the group changes dimensions. Also fired when the user scrolls. |

### Example
````lua
local list = LibStub('Sushi-3.2').FauxScroll(parent, 10, 20)
list:SetNumEntries(#myData)
list:SetChildren(function(list)
  for i = list:First(), list:Last() do
    list:Add('Header', myData[i])
  end
end)
list:SetPoint('TOPLEFT')
````
