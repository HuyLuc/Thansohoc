# Project Directory Tree

```
e:/Thansohoc/
├── .env
├── .git/
├── .gitignore
├── .vscode/
├── app/
│   ├── api/
│   │   ├── main.py
│   │   ├── routes.py
│   │   └── __init__.py
│   └── ui/
│       ├── gradio_app.py
│       └── streamlit_app.py
├── configs/
│   ├── api_keys.yaml
│   ├── config.yaml
│   ├── models.yaml
│   └── prompts.yaml
├── data/
│   ├── processed/
│   │   └── chunks.json
│   ├── raw/
│   │   ├── metadata_sachmoi_thansohoc.json
│   │   ├── metadata_thansohoc.json
│   │   ├── metadata_tracuuthansohoc.json
│   │   ├── metadata_tracuuthansohoc_full.json
│   │   ├── pdfs/
│   │   │   ├── GIẢI ĐOÁN VẬN MỆNH BẰNG THẦN SỐ HỌC.pdf
│   │   │   ├── M_t_M__Th_n_S__h_c___Nh_ng_Con_S__Thay___i_Cu_c___.pdf
│   │   │   └── Thay Doi Cuoc Song Voi Nhan So Hoc - Le Do Quynh Huong.pdf
│   │   └── texts/
│   │       ├── 10_L_u_____t_t_n_con_theo_th_n_s__h_c_2025_b__m__c.txt
│   │       ├── ... (many .txt files)
│   │       └── __Ngh_a_C_c_Con_S____Gi_i_M____Ngh_a_C_c_Con_S__0-.txt
│   ├── README.md
│   └── vectordb/
│       └── chroma/
├── logs/ (empty)
├── QUICK_COMMAND_REFERENCE.md
├── QUICK_START_GUIDE.md
├── README.md
├── requirements.txt
├── scripts/
│   ├── crawl_cellphones_cach_tinh_than_so_hoc.py
│   ├── crawl_lensxoan_so_chu_dao.py
│   ├── crawl_lensxoan_so_chu_dao_1.py
│   ├── crawl_lensxoan_so_chu_dao_10.py
│   ├── crawl_lensxoan_so_chu_dao_11.py
│   ├── crawl_lensxoan_so_chu_dao_2.py
│   ├── crawl_lensxoan_so_chu_dao_22_4.py
│   ├── crawl_lensxoan_so_chu_dao_3.py
│   ├── crawl_lensxoan_so_chu_dao_4.py
│   ├── crawl_lensxoan_so_chu_dao_5.py
│   ├── crawl_lensxoan_so_chu_dao_6.py
│   ├── crawl_lensxoan_so_chu_dao_7.py
│   ├── crawl_lensxoan_so_chu_dao_8.py
│   ├── crawl_lensxoan_so_chu_dao_9.py
│   ├── crawl_thansohocchuyensau_ducphuc.py
│   ├── crawl_thansohocchuyensau_erik.py
│   ├── crawl_thansohocchuyensau_hieuthuhai.py
│   ├── crawl_thansohocchuyensau_issac.py
│   ├── crawl_thansohocchuyensau_midu.py
│   ├── crawl_thansohocchuyensau_phamnhatvuong.py
│   ├── crawl_thayphongvu_sontung.py
│   ├── crawl_vietnamworks_billgates.py
│   ├── ingest_data.py
│   ├── manage.py
│   ├── setup.py
│   ├── setup_vectordb.py
│   └── test_rag.py
├── src/
│   ├── chatbot/
│   │   ├── bot.py
│   │   ├── conversation.py
│   │   ├── __init__.py
│   │   └── __pycache__/
│   ├── data_processing/
│   │   ├── embeddings.py
│   │   ├── pdf_loader.py
│   │   ├── text_splitter.py
│   │   └── __init__.py
│   ├── llm/
│   │   ├── api_key_manager.py
│   │   ├── model_handler.py
│   │   ├── model_manager.py
│   │   ├── prompt_templates.py
│   │   ├── providers/
│   │   │   ├── deepseek_provider.py
│   │   │   ├── gemini_provider.py
│   │   │   ├── groq_provider.py
│   │   │   ├── openai_provider.py
│   │   │   └── __init__.py
│   │   └── __init__.py
│   ├── numerology/
│   │   ├── calculator.py
│   │   ├── name_converter.py
│   │   ├── __init__.py
│   │   └── __pycache__/
│   ├── rag/
│   │   ├── retriever.py
│   │   ├── vector_store.py
│   │   ├── __init__.py
│   │   └── __pycache__/
│   └── __init__.py
├── tests/
│   ├── test_chatbot.py
│   ├── test_numerology.py
│   └── test_rag.py
├── TONG_QUAN_HT.md
├── venv/
```