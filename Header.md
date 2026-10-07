Header is a [button](https://warcraft.wiki.gg/wiki/Widget_API#Button) class which inherits from [Clickable](Clickable) and provides buttons that only display text. Unless a width is specified using `:SetWidth`, headers  automatically resize to fill their parents width.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/Header.png)

### Methods
|Name|Description|
|:--|:--|
| SetLabel(label)| Alias for `:SetText` |
| GetLabel()| Alias for `:GetText` |
| SetUnderlined(underlined) | Sets whether a white line should appear bellow the text. |
| IsUnderlined() | Returns whether a white line is being displayed bellow the text. |
| SetHighlightFactor(factor) | Sets the factor by which color escape sequences in text should be highlighted on mouse-over. |
| GetHighlightFactor() | Returns color escape sequence highlight factor. |

### Example
````lua
local title = LibStub('Sushi-3.2').Header(parent, 'Header')
title:SetUnderlined(true)

local text = LibStub('Sushi-3.2').Header(parent, nil, 'GameFontHighlightSmall')
text:SetText('This is the power of headers. Great for writing text and sectioning menus.')
````