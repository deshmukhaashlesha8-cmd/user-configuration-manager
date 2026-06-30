test_settings = {
    "theme" : "dark",
    "langauge" : "english",
    "notification" : "enabled"
}

def add_setting(settings,setting):
   key,value=setting
   key = key.lower()
   value = value.lower()

   if key in settings:
      return f"setting'{key}'already exits! connot add a new setting with this name"
   
   settings[key] = value
   return f"setting '{key}' added with value '{value}'successfully!"

def update_setting(settings,setting):
   key,value = setting
   key = key.lower()

   if key in settings:
      settings[key]= value
      return f"setting '{key}' updated to '{value}' successfully !"
   
   return f"setting '{key}' does not  exist that succesfully done is "

def delete_setting(settings,key):
   key= key.lower()

   if key in settings:
      del settings[key]
      return f"setting '{key}' deleted successfully!"
   
   return "setting not found!"

def view_settings(settings):
   if not settings:
      return "no setting available"
   
   result="current user settings:\n"

   for key,value in settings.items():
      result+= f"{key.capitalize()}:{value}\n"

      return result