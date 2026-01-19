<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CNN Image Classifier - Demo</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50 min-h-screen">
    <div class="bg-white shadow-md border-b border-gray-200">
        <div class="max-w-7xl mx-auto px-6 py-4">
            <div class="flex items-center space-x-3">
                <div class="p-2 bg-gradient-to-br from-blue-500 to-indigo-600 rounded-lg text-white text-2xl">🧠</div>
                <div>
                    <h1 class="text-2xl font-bold text-gray-900">CNN Image Classifier</h1>
                    <p class="text-sm text-gray-600">Deep Learning Inference System</p>
                </div>
            </div>
        </div>
    </div>

    <div class="max-w-7xl mx-auto px-6 py-8">
        <div class="flex space-x-1 bg-white rounded-lg p-1 shadow-sm mb-6 overflow-x-auto">
            <button onclick="switchTab('upload')" id="tab-upload" class="tab-btn active px-4 py-2 rounded font-medium whitespace-nowrap">📤 Upload</button>
            <button onclick="switchTab('config')" id="tab-config" class="tab-btn px-4 py-2 rounded font-medium whitespace-nowrap">⚙️ Config</button>
            <button onclick="switchTab('arch')" id="tab-arch" class="tab-btn px-4 py-2 rounded font-medium whitespace-nowrap">🏗️ Architecture</button>
            <button onclick="switchTab('perf')" id="tab-perf" class="tab-btn px-4 py-2 rounded font-medium whitespace-nowrap">📊 Performance</button>
        </div>

        <div id="content-upload" class="tab-content">
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <div class="bg-white rounded-xl shadow-lg p-6">
                    <h2 class="text-xl font-bold mb-4">🖼️ Image Upload</h2>
                    <div id="uploadArea" onclick="document.getElementById('fileInput').click()" class="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center cursor-pointer hover:border-blue-400 transition">
                        <div id="placeholder">
                            <div class="text-6xl mb-4">📤</div>
                            <p class="font-medium">Click to upload image</p>
                            <p class="text-sm text-gray-500">JPG, PNG (max 5MB)</p>
                        </div>
                        <img id="preview" class="hidden max-h-64 mx-auto rounded-lg">
                    </div>
                    <input type="file" id="fileInput" accept="image/*" class="hidden">
                    <button onclick="classify()" id="classifyBtn" disabled class="w-full mt-6 py-3 rounded-lg font-medium bg-gray-300 text-gray-500 cursor-not-allowed">Run Classification</button>
                </div>
                <div class="bg-white rounded-xl shadow-lg p-6">
                    <h2 class="text-xl font-bold mb-4">Prediction Results</h2>
                    <div id="results">
                        <div class="text-center py-12 text-gray-400">
                            <div class="text-6xl mb-4">⚠️</div>
                            <p>Upload an image to see results</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <div id="content-config" class="tab-content hidden">
            <div class="bg-white rounded-xl shadow-lg p-6">
                <h2 class="text-xl font-bold mb-6">Model Configuration</h2>
                <div class="grid md:grid-cols-2 gap-6">
                    <div>
                        <label class="block text-sm font-semibold mb-2">CNN Architecture</label>
                        <select id="arch" class="w-full px-4 py-2 border rounded-lg">
                            <option value="custom">Custom CNN (150K params)</option>
                            <option value="resnet">ResNet50 (25M params)</option>
                            <option value="vgg">VGG16 (15M params)</option>
                        </select>
                    </div>
                    <div>
                        <label class="block text-sm font-semibold mb-2">Dropout: <span id="dropVal">0.5</span></label>
                        <input type="range" id="dropout" min="0" max="0.7" step="0.1" value="0.5" class="w-full">
                    </div>
                    <label class="flex items-center space-x-2">
                        <input type="checkbox" id="bn" checked class="w-4 h-4">
                        <span class="text-sm font-semibold">Batch Normalization</span>
                    </label>
                    <label class="flex items-center space-x-2">
                        <input type="checkbox" id="tl" class="w-4 h-4">
                        <span class="text-sm font-semibold">Transfer Learning</span>
                    </label>
                </div>
            </div>
        </div>

        <div id="content-arch" class="tab-content hidden">
            <div class="bg-white rounded-xl shadow-lg p-6">
                <h2 class="text-xl font-bold mb-6">Network Architectures</h2>
                <div class="space-y-6" id="archDetails"></div>
            </div>
        </div>

        <div id="content-perf" class="tab-content hidden">
            <div class="bg-white rounded-xl shadow-lg p-6 mb-6">
                <h2 class="text-xl font-bold mb-4">Performance Comparison</h2>
                <table class="w-full text-sm">
                    <thead class="bg-gray-50">
                        <tr><th class="px-4 py-2 text-left">Model</th><th class="px-4 py-2">Accuracy</th><th class="px-4 py-2">Params</th><th class="px-4 py-2">Time</th></tr>
                    </thead>
                    <tbody class="divide-y">
                        <tr><td class="px-4 py-2">Custom CNN</td><td class="px-4 py-2">94.2%</td><td class="px-4 py-2">150K</td><td class="px-4 py-2">45ms</td></tr>
                        <tr><td class="px-4 py-2">ResNet50</td><td class="px-4 py-2">97.8%</td><td class="px-4 py-2">25M</td><td class="px-4 py-2">120ms</td></tr>
                        <tr><td class="px-4 py-2">VGG16</td><td class="px-4 py-2">96.5%</td><td class="px-4 py-2">15M</td><td class="px-4 py-2">95ms</td></tr>
                    </tbody>
                </table>
            </div>
            <div class="grid md:grid-cols-3 gap-6">
                <div class="bg-gradient-to-br from-blue-500 to-indigo-600 rounded-xl p-6 text-white">
                    <div class="text-sm mb-2">Training Accuracy</div>
                    <div class="text-4xl font-bold">96.8%</div>
                </div>
                <div class="bg-gradient-to-br from-green-500 to-teal-600 rounded-xl p-6 text-white">
                    <div class="text-sm mb-2">Validation Accuracy</div>
                    <div class="text-4xl font-bold">94.2%</div>
                </div>
                <div class="bg-gradient-to-br from-purple-500 to-pink-600 rounded-xl p-6 text-white">
                    <div class="text-sm mb-2">Avg Inference</div>
                    <div class="text-4xl font-bold">75ms</div>
                </div>
            </div>
        </div>
    </div>

    <script>
        const classes = ['Airplane','Automobile','Bird','Cat','Deer','Dog','Frog','Horse','Ship','Truck'];
        const archs = {
            custom: {name:'Custom CNN',layers:['Conv2D(32)','BatchNorm','MaxPool','Conv2D(64)','BatchNorm','MaxPool','Dense(128)','Dropout(0.5)','Dense(10)'],acc:'94.2%'},
            resnet: {name:'ResNet50',layers:['ResNet50(Pretrained)','GlobalAvgPool','Dense(256)','Dropout(0.3)','Dense(10)'],acc:'97.8%'},
            vgg: {name:'VGG16',layers:['VGG16(pretrained)','Flatten','Dense(512)','Dropout(0.5)','Dense(10)'],acc:'96.5%'}
        };
        let img = null;

        document.getElementById('fileInput').onchange = e => {
            const f = e.target.files[0];
            if(f && f.type.startsWith('image/')) {
                img = f;
                const r = new FileReader();
                r.onload = () => {
                    document.getElementById('preview').src = r.result;
                    document.getElementById('preview').classList.remove('hidden');
                    document.getElementById('placeholder').classList.add('hidden');
                };
                r.readAsDataURL(f);
                document.getElementById('classifyBtn').disabled = false;
                document.getElementById('classifyBtn').className = 'w-full mt-6 py-3 rounded-lg font-medium bg-gradient-to-r from-blue-500 to-indigo-600 text-white hover:shadow-lg transition';
            }
        };

        function classify() {
            if(!img) return;
            document.getElementById('classifyBtn').innerHTML = '<div class="flex items-center justify-center"><div class="animate-spin rounded-full h-5 w-5 border-b-2 border-white mr-2"></div>Processing...</div>';
            document.getElementById('classifyBtn').disabled = true;
            
            setTimeout(() => {
                const arch = document.getElementById('arch').value;
                const base = arch==='resnet'?0.95:arch==='vgg'?0.92:0.88;
                const bn = document.getElementById('bn').checked?0.02:0;
                const drop = parseFloat(document.getElementById('dropout').value)>0.3?0.01:-0.01;
                const top = base+bn+drop;
                
                const idx = Math.floor(Math.random()*classes.length);
                const res = classes.map((c,i) => ({
                    class:c,
                    conf:i===idx?top:(1-top)*Math.random()*0.3
                })).sort((a,b)=>b.conf-a.conf).slice(0,5);
                
                document.getElementById('results').innerHTML = `
                    <div class="bg-gradient-to-r from-blue-50 to-indigo-50 rounded-lg p-4 border-2 border-blue-200 mb-6">
                        <div class="text-sm text-blue-600 mb-1">Top Prediction</div>
                        <div class="text-2xl font-bold">${res[0].class}</div>
                        <div class="text-3xl font-bold text-blue-600">${(res[0].conf*100).toFixed(2)}%</div>
                    </div>
                    <div class="space-y-3">
                        ${res.map(r=>`
                            <div>
                                <div class="flex justify-between text-sm mb-1">
                                    <span class="font-medium">${r.class}</span>
                                    <span>${(r.conf*100).toFixed(2)}%</span>
                                </div>
                                <div class="w-full bg-gray-200 rounded-full h-2">
                                    <div class="bg-gradient-to-r from-blue-500 to-indigo-600 h-2 rounded-full" style="width:${r.conf*100}%"></div>
                                </div>
                            </div>
                        `).join('')}
                    </div>
                `;
                document.getElementById('classifyBtn').innerHTML = 'Run Classification';
                document.getElementById('classifyBtn').disabled = false;
            }, 1500);
        }

        function switchTab(tab) {
            document.querySelectorAll('.tab-btn').forEach(b=>b.className='tab-btn px-4 py-2 rounded font-medium whitespace-nowrap text-gray-600 hover:bg-gray-100');
            document.querySelectorAll('.tab-content').forEach(c=>c.classList.add('hidden'));
            document.getElementById('tab-'+tab).className='tab-btn active px-4 py-2 rounded font-medium whitespace-nowrap bg-gradient-to-r from-blue-500 to-indigo-600 text-white';
            document.getElementById('content-'+tab).classList.remove('hidden');
        }

        document.getElementById('dropout').oninput = e => {
            document.getElementById('dropVal').textContent = e.target.value;
        };

        document.getElementById('content-arch').innerHTML = '<div class="bg-white rounded-xl shadow-lg p-6"><h2 class="text-xl font-bold mb-6">Network Architectures</h2><div class="space-y-6">'+
        Object.entries(archs).map(([k,a])=>`
            <div class="border rounded-lg p-4">
                <div class="flex justify-between mb-4">
                    <h3 class="text-lg font-bold">${a.name}</h3>
                    <span class="px-3 py-1 bg-green-100 text-green-700 rounded-full text-xs">${a.acc}</span>
                </div>
                <div class="space-y-2">
                    ${a.layers.map((l,i)=>`<div class="flex items-center space-x-3">
                        <div class="w-8 h-8 rounded bg-gradient-to-br from-blue-400 to-indigo-500 text-white flex items-center justify-center text-xs font-bold">${i+1}</div>
                        <div class="flex-1 px-4 py-2 bg-gray-50 rounded border"><code class="text-sm">${l}</code></div>
                    </div>`).join('')}
                </div>
            </div>
        `).join('')+'</div></div>';
    </script>
</body>
</html>

