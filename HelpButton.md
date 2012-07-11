HelpButton is a button class which inherits from the [ButtonBase](ButtonBase) class and provides a question mark appearance. It does not expose any extra functionality.

### Example
    # Example
    myButton = SushiHelpButton()
    myButton:SetTip('Help', 'Looking for help? Then press this button!')
    myButton:SetPoint('TopRight')
    
    myButton:SetCall('OnClick', function(myButton)
    	print("You've just asked for help.")
    end)