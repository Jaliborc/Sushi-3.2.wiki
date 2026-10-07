OptionsGroup is a [frame](https://warcraft.wiki.gg/wiki/UIOBJECT_Frame) class which inherits from [Group](Group) and implements an entry in the in-game **Settings** panel, registered through the native `Settings` API. It is the recommended way to build addon settings screens with Sushi.

### Methods
|Name|Description|
|:--|:--|
| Open | Opens the settings panel and selects this category. |
| SetTitle (title) | Sets the title displayed as a [Header](Header) at the top of the group. |
| GetTitle | Returns the category title. |
| SetSubtitle (subtitle) | Sets the subtitle displayed below the title. |
| GetSubtitle | Returns the category subtitle. |
| SetFooter (footer) | Sets a small, disabled-font text displayed at the bottom right corner. |
| GetFooter | Returns the footer text. |

### Calls
|Name|Description|
|:--|:--|
| OnRefresh | Fired when the settings panel requests a refresh of the category. |
| OnDefaults | Fired when the user clicks the **Reset** button. |
| OnCancel | Fired when the user clicks the **Cancel** button. |
| OnOkay | Fired when the user clicks the **Done** button. |

Inherited from [Group](Group): `OnResize`, `OnChildren`.

### Example
````lua
local settings = LibStub('Sushi-3.2').OptionsGroup('MyAddon', 'General')
settings:SetTitle('My Addon')
settings:SetSubtitle('General settings')
settings:SetFooter('Thanks for using My Addon!')

settings:SetChildren(function(group)
  group:Add('Check', 'Show minimap button')
  group:Add('Slider', 'Alpha', 50, 0, 100):SetPattern('%s%%')
end)

settings:SetCall('OnOkay', function(settings)
  -- save the values here
end)

settings:Open()
````
