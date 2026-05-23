import os
import json

workspace = r"d:\KAPITA SELEKTA SMSTR 6\STADIUM_MELBOURNE_NEW4\STADIUM_MELBOURNE_geojson_uid_f918a8b1-9c77-45d8-9c50-989db73fd942"

def main():
    # Read files
    with open(os.path.join(workspace, "template.html"), "r", encoding="utf-8") as f:
        html = f.read()
    
    with open(os.path.join(workspace, "styles.css"), "r", encoding="utf-8") as f:
        css = f.read()
        
    with open(os.path.join(workspace, "app.js"), "r", encoding="utf-8") as f:
        js = f.read()
        
    with open(os.path.join(workspace, "STADIUM_MELBOURNE.geojson"), "r", encoding="utf-8") as f:
        geojson = f.read()
        
    # Inject GeoJSON
    js_injected = f"const geojsonData = {geojson};\n\n{js}"
    
    # Inject CSS & JS into HTML
    html = html.replace("/* CSS_PLACEHOLDER */", css)
    html = html.replace("// DATA_PLACEHOLDER\n        // JS_PLACEHOLDER", js_injected)
    
    # Write final index.html
    with open(os.path.join(workspace, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
        
    # Create run.bat
    bat_content = '@echo off\nstart chrome "%~dp0index.html"\n'
    with open(os.path.join(workspace, "run.bat"), "w", encoding="utf-8") as f:
        f.write(bat_content)
        
    # Clean up temp files
    os.remove(os.path.join(workspace, "template.html"))
    os.remove(os.path.join(workspace, "styles.css"))
    os.remove(os.path.join(workspace, "app.js"))
    
    print("Bundle complete. index.html and run.bat generated successfully.")

if __name__ == "__main__":
    main()
