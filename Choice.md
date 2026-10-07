DropChoice is a [button](https://warcraft.wiki.gg/wiki/Widget_API#Button) class which inherits from [Labeled](Labeled) and provides a single-choice dropdown, styled after the native `WowStyle1DropdownTemplate`. Clicking it opens a taint-free menu generated with the native `Menu` API.

### Methods
|Name|Description|
|:--|:--|
| SetValue (value) | Sets which choice is selected, identified by its `key`. |
| GetValue | Returns the key of the currently selected choice. |
| AddChoices (key [,text] [,tip]) | Adds a new choice identified by `key`. If `text` is not provided, `key` will be used as the display text. If `tip` is set, a mouse-hover tooltip will be provided for the choice. |
| AddChoices (choice) | Same as above, but using table form: `{key = ..., text = ..., tip = ...}`. |
| AddChoices (choices) | If a list of choices is provided, the object will register them all. |
| GetChoices | Returns the list of registered choices. |

`Add` is an alias of `AddChoices`.

### Calls
|Name|Description|
|:--|:--|
| OnValue (value), OnInput (value)| Fired when a choice is selected by the user. Passes the choice's key. |
| OnUpdate | Fired after `OnValue` and `OnInput`. |

### Example
````lua
local myMenu = LibStub('Sushi-3.2').DropChoice(parent, 'My Awesome Dropdown')
myMenu:SetPoint('CENTER')

myMenu:AddChoices('Salmon')
myMenu:AddChoices('Grouper')
myMenu:AddChoices('None')

myMenu:SetCall('OnInput', function(myMenu, value)
  if value == 'None' then
    print('Not hungry?')
  else
    print('You cannot have it.')
  end
end)
````
