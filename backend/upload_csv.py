import requests
p = r"C:\Users\shiva\OneDrive\Desktop\ChemEquipmentVisualizer\sample_equipment_data.csv"
with open(p,'rb') as f:
    files={'file':('sample_equipment_data.csv',f,'text/csv')}
    r = requests.post('http://localhost:8000/api/datasets/upload_csv/', files=files, data={'name':'sample_upload'})
    print(r.status_code)
    print(r.text)
