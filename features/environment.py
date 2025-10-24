def before_scenario(context, scenario):
    pass

def after_scenario(context, scenario):
    try:
        if hasattr(context, 'driver') and context.driver:
            context.driver.quit()
    except Exception:
        pass
