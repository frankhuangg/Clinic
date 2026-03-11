import os
import jieba
import jieba.analyse

# 1. 載入自定義辭典 (確保能精準切出如「三尖瓣」、「白血球」等醫療專有名詞)
jieba.load_userdict('./userdict.txt')

# 2. 載入停用詞字典 (直接讓 Jieba 底層幫你過濾，不需要自己寫迴圈)
# 請確保目錄下有 stopword.txt 檔案
if os.path.exists('stopword.txt'):
    jieba.analyse.set_stop_words('stopword.txt')

# 使用 with 確保檔案資源正確開啟與關閉
def savefile(savepath, content):
    with open(savepath, 'w', encoding='utf-8', errors='ignore') as fp:
        fp.write(content)

def readfile(path):
    with open(path, "r", encoding='utf-8', errors='ignore') as fp:
        return fp.read()

corpus_path = "train/"      # 未分詞分類語料庫路徑
seg_path = "train_seg/"     # 分詞後分類語料庫路徑

# 獲取未分詞目錄下所有子目錄
catelist = os.listdir(corpus_path) 
for mydir in catelist:
    class_path = os.path.join(corpus_path, mydir)
    seg_dir = os.path.join(seg_path, mydir)
    
    # 是否存在，不存在則創建目錄
    if not os.path.exists(seg_dir): 
        os.makedirs(seg_dir)

    # 列舉當前分類目錄下所有文件
    file_list = os.listdir(class_path) 
    for file_path in file_list:
        fullname = os.path.join(class_path, file_path)
        print(f"正在處理: {fullname}")
        
        # 讀取文件內容並刪除換行和多餘的空格
        content = readfile(fullname).strip().replace("\n", "")
        
        # 使用 TF-IDF / IWF 萃取前 20 個關鍵字與權重
        # content_seg 的格式會是: [('關鍵字1', 0.123), ('關鍵字2', 0.089), ...]
        content_seg = jieba.analyse.extract_tags(content, topK=20, withWeight=True, allowPOS=()) 
        
        # 整理萃取結果，準備寫入檔案
        result_lines = []
        for word, weight in content_seg:
            # 將關鍵字與權重組合成字串，並用 Tab 或逗號隔開
            result_lines.append(f"{word}\t{weight:.4f}")
            
        # 將結果儲存 (注意：移出迴圈，一次性將整個 list 寫入檔案)
        save_fullname = os.path.join(seg_dir, file_path)
        savefile(save_fullname, "\n".join(result_lines))

print("✅ 所有文本斷詞與特徵萃取已完成！")