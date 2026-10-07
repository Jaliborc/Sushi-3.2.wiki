RedButton is a [button](https://warcraft.wiki.gg/wiki/Widget_API#Button) class which inherits from [TextedClickable](TextedClickable) and provides the standard blue/gray push buttons found throughout the game, styled after the native `UIPanelButtonNoTooltipTemplate`. It does not provide any additional API.

### Example
````lua
local red = LibStub('Sushi-3.2').RedButton()
red:SetLabel('Bacon')
red:SetSmall(true)
red:SetCall('OnClick', function(red, mouseButton)
  print("You've just ordered some small bacon.")
end)
````
