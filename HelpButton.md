HelpButton is a [button](http://wowprogramming.com/docs/widgets/Button) class which inherits from [ButtonBase](ButtonBase) and provides buttons with a question mark appearance. It does not expose any extra functionality.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/HelpButton.png)

### Example
    myButton = SushiHelpButton()
    myButton:SetTip('Help', 'Looking for help? Then press this button!')
    myButton:SetPoint('TopRight')
    
    myButton:SetCall('OnClick', function(myButton)
    	print("You've just asked for help.")
    end)