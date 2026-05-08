with open("/home/dldx/gh/智能靶标查找系统/backend/api/tasks.py", "r") as f:
    content = f.read()

old_text = """            # 用sigmoid压缩，将raw_confidence(0~1.0)映射到(0.1, 0.95)
            # 避免极端值和扎堆1.0
            import math
            confidence = 0.1 + 0.85 / (1.0 + math.exp(-6.0 * (raw_confidence - 0.45)))"""

new_text = """            # 用sigmoid压缩，将raw_confidence(0~1.0)映射到(0.1, 0.95)
            # 避免极端值和扎堆1.0
            import math
            confidence = 0.1 + 0.85 / (1.0 + math.exp(-6.0 * (raw_confidence - 0.45)))
            add_task_log(task_id, "info", f"DBG {target}: raw={raw_confidence:.4f} sig={confidence:.4f} lig={ligand_s:.3f} dj={docking_s_adjusted:.3f} net={network_s:.3f} sc={strategy_count} be={binding_energy}")"""

if old_text in content:
    content = content.replace(old_text, new_text, 1)
    with open("/home/dldx/gh/智能靶标查找系统/backend/api/tasks.py", "w") as f:
        f.write(content)
    print("PATCHED")
else:
    print("NOT FOUND")
    # Search for what's actually there
    idx = content.find("confidence = 0.1")
    if idx >= 0:
        print("ACTUAL:", repr(content[idx-20:idx+100]))
