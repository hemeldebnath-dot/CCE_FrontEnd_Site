#NAME: Hemel Debnath
#New York State Department of Transportation
#Front End Website to Produce Some Reports Easily


#Note: We can name this file anything other than "app.py"
import webview 
import os 

#API Object which will help us communicate with the JavaScript
class Api:
    def __init__(self, window=None):
        self.window = window 

        #Sets Window for our executable


#Main Function
if __name__ == '__main__':
    #Create API Object
    api = Api()
    window = webview.create_window(
        'CCE Report Submission Site', #Name of Our Executable/App
        url=f'file://{os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cce.html')}', #Access Absolute Path to Our HTML file
        min_size= (800, 800), #Size of our window (800px x 800px)
        js_api = api 
    )

    api.window = window #Set Window of our API as current window 
    #Start/Open up the Web Application
    webview.start(debug=False)