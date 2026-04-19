document.addEventListener('DOMContentLoaded', function() {
    // 图像上传表单处理
    const uploadForm = document.getElementById('upload-form');
    if (uploadForm) {
        uploadForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const formData = new FormData(this);
            const resultsDiv = document.getElementById('results');
            
            resultsDiv.innerHTML = '<p>正在处理...</p>';
            
            fetch('/api/retrieve', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    resultsDiv.innerHTML = `<p class="error">错误: ${data.error}</p>`;
                } else {
                    displayResults(data.results);
                }
            })
            .catch(error => {
                resultsDiv.innerHTML = `<p class="error">请求失败: ${error.message}</p>`;
            });
        });
    }
    
    // 显示检索结果
    function displayResults(results) {
        const resultsDiv = document.getElementById('results');
        if (results.length === 0) {
            resultsDiv.innerHTML = '<p>未找到相似图像</p>';
            return;
        }
        
        let html = '<div class="image-grid">';
        results.forEach(result => {
            html += `
                <div class="image-item">
                    <img src="${result.image_path}" alt="相似图像">
                    <p>相似度: ${result.score.toFixed(2)}</p>
                </div>
            `;
        });
        html += '</div>';
        resultsDiv.innerHTML = html;
    }
    
    // 加载历史记录
    function loadHistory(page = 1) {
        const historyDiv = document.getElementById('history');
        if (!historyDiv) return;
        
        historyDiv.innerHTML = '<p>加载中...</p>';
        
        fetch(`/api/history?page=${page}&per_page=10`)
            .then(response => response.json())
            .then(data => {
                displayHistory(data);
            })
            .catch(error => {
                historyDiv.innerHTML = `<p class="error">加载失败: ${error.message}</p>`;
            });
    }
    
    // 显示历史记录
    function displayHistory(data) {
        const historyDiv = document.getElementById('history');
        if (!data.items || data.items.length === 0) {
            historyDiv.innerHTML = '<p>暂无历史记录</p>';
            return;
        }
        
        let html = `
            <table class="history-table">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>查询类型</th>
                        <th>查询数据</th>
                        <th>结果数量</th>
                        <th>创建时间</th>
                    </tr>
                </thead>
                <tbody>
        `;
        
        data.items.forEach(item => {
            html += `
                <tr>
                    <td>${item.id}</td>
                    <td>${item.query_type}</td>
                    <td>${item.query_data}</td>
                    <td>${item.results_count}</td>
                    <td>${new Date(item.created_at).toLocaleString()}</td>
                </tr>
            `;
        });
        
        html += '</tbody></table>';
        
        // 添加分页
        if (data.pages > 1) {
            html += '<div class="pagination">';
            for (let i = 1; i <= data.pages; i++) {
                html += `<a href="#" ${i === data.current_page ? 'class="active"' : ''} onclick="loadHistory(${i}); return false;">${i}</a>`;
            }
            html += '</div>';
        }
        
        historyDiv.innerHTML = html;
    }
    
    // 初始加载历史记录
    loadHistory();
});