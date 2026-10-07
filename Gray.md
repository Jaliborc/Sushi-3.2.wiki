GrayButton is a [button](https://warcraft.wiki.gg/wiki/Widget_API#Button) class which inherits from [RedButton](Red) and provides buttons with a constant gray background, even when enabled. It is typically used for secondary actions.

It does not provide any additional API.

### Example
````lua
local gray = LibStub('Sushi-3.2').GrayButton()
gray:SetTip('Reset', 'Click to reset.')
gray:SetText('Reset')
gray:SetCall('OnClick', function(gray)
  print("Are you sure you want to reset?")
end)
````
