// backend/static/js/main.js
document.addEventListener('DOMContentLoaded', () => {
    // Yield analyze
    const analyzeBtn = document.getElementById('analyzeBtn');
    if (analyzeBtn) {
      analyzeBtn.addEventListener('click', async () => {
        const crop = document.getElementById('crop').value;
        const lat = document.getElementById('lat').value;
        const lon = document.getElementById('lon').value;
        const files = document.getElementById('images').files;
        if (!lat || !lon) { alert('Please enter lat and lon'); return; }
  
        const images = [];
        if (files.length > 0) {
          for (let i=0;i<files.length;i++){
            const b64 = await fileToBase64(files[i]);
            images.push(b64.split(',')[1]);
          }
        }
  
        show('loading', true);
        try {
          const res = await fetch('/yield-predictor/api/analyze', {
            method: 'POST',
            headers: {'Content-Type':'application/json'},
            body: JSON.stringify({crop, lat, lon, images})
          });
          const data = await res.json();
          document.getElementById('aiText').innerText = data.ai_insight || '';
          document.getElementById('debug').textContent = JSON.stringify(data, null, 2);
          show('resultCard', true);
        } catch (e) { alert('Error: '+e); }
        finally { show('loading', false); }
      });
    }
  
    // Water compute
    const computeBtn = document.getElementById('computeBtn');
    if (computeBtn) {
      computeBtn.addEventListener('click', async () => {
        const yieldVal = document.getElementById('yield').value || 0;
        const lat = document.getElementById('lat').value;
        const lon = document.getElementById('lon').value;
        const period = document.getElementById('period').value || 30;
        if (!lat || !lon) { alert('Please enter lat and lon'); return; }
        show('loading2', true);
        try {
          const res = await fetch('/water-productivity/api/compute', {
            method: 'POST',
            headers: {'Content-Type':'application/json'},
            body: JSON.stringify({yield_kg_m2: yieldVal, lat, lon, period_days: period})
          });
          const data = await res.json();
          document.getElementById('debug2').textContent = JSON.stringify(data, null, 2);
          show('resultCard2', true);
        } catch (e) { alert('Error: '+e); }
        finally { show('loading2', false); }
      });
    }
  
    function fileToBase64(file){
      return new Promise((resolve,reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(reader.result);
        reader.onerror = reject;
        reader.readAsDataURL(file);
      });
    }
  
    function show(id, visible){
      const el = document.getElementById(id);
      if (!el) return;
      if (visible) el.classList.remove('hidden'); else el.classList.add('hidden');
    }
  });
  