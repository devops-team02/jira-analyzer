### **IMPORTANT!!!** 
For local development, ensure you have installed and activated GitLeaks:


```shell
pip install pre-commit # for linux/Windows
```
```shell
brew install pre-commit # for macOS
```
And activate it using the following command in the root directory of the project:
```
pre-commit install
```
---
### Run guide
To run the project, first install the dependencies using the following command:

```pip install -r requirements.txt```

Then run the main.py file using the following command:

```python main.py```

*Make sure .env file exists.*

`main.py` will run the application and you can sure it works by checking the https://localhost:5000/ in your browser. 
While the application is running, it will send feedback at 9:00 AM and 7:00 PM every day. 
Also you can run :

```python run.py --once```

So that the application will send feedback once and exit.