from fastapi import FastAPI

app = FastAPI()

@app.post("/analyze_popup")
async def analyze_popup(screenshot: str):
    # Logic to analyze screenshots for popup types
    return {"result": "popup analyzed"}

@app.post("/extract_counter_data")
async def extract_counter_data(screenshot: str):
    # Logic to extract data from counter tables
    return {"result": "counter data extracted"}

@app.post("/decide_next_action")
async def decide_next_action(data: str):
    # Logic to determine next action
    return {"result": "next action decided"}

@app.post("/validate_screenshot")
async def validate_screenshot(screenshot: str):
    # Logic to validate if screenshot is as expected
    return {"result": "screenshot validated"}