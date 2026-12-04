#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""论文图生成（只用 results/ 的 CSV/JSON 与配置；不训练、不改数据）。

输出：
  paper/figures/fig1_protocol.pdf
  paper/figures/fig2_maps.pdf
  paper/figures/fig3_trajectories.pdf
  paper/figures/fig4_forest.pdf
  paper/figures/fig5_failure_modes.pdf
  paper/figures/fig6_f1_vs_c0.pdf
  paper/figures/fig7_mde.pdf
  paper/figures/manifest.json

规则（写死在脚本里，跑完不改）：
- 每个数字从 CSV/JSON 读取；脚本内不写死结果数值（只写路径、阈值定义与样式）。
- 开头 assert 关键数据行数；不符直接退出。
- 图 3 用确定性回放（不训练），回放步数必须与 episodes.csv 一致，否则退出。
- 黑白可分辨：线型 + 标记 + 灰度；PDF 矢量（fonttype 42）。

用法：python scripts/paper_figures.py
"""
import csv
import json
import os
import sys
from datetime import datetime

import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO not in sys.path:
    sys.path.insert(0, REPO)
if os.path.join(REPO, "scripts") not in sys.path:
    sys.path.insert(0, os.path.join(REPO, "scripts"))

from utils.config_loader import load_config  # noqa: E402
from utils.metrics import km_median  # noqa: E402
from envs.continuous_env import ContinuousSearchEnv  # noqa: E402

ACTION_ANGLES = ContinuousSearchEnv.ACTION_ANGLES
from envs.maps.factory import build_all_maps, load_maps_config  # noqa: E402
from algorithms.dqn.agent import DQNAgent  # noqa: E402
from algorithms.sac.agent import SACAgent  # noqa: E402
from algorithms.coverage_greedy import CoverageGreedySearch  # noqa: E402
import gate3_cases as g3  # noqa: E402

OUT_DIR = os.path.join(REPO, "paper", "figures")
GATE2 = os.path.join(REPO, "results", "gate2_20261203")
GATE2_SUMMARY = os.path.join(GATE2, "gate2_summary.json")
F1_TAG = os.path.join(REPO, "results", "f1_frontier_20261204")
F1_SUMMARY = os.path.join(F1_TAG, "f1_summary.json")
GATE3 = os.path.join(REPO, "results", "gate3_20261204")
FAIL_MODES = os.path.join(GATE3, "failure_modes.csv")
GATE1 = os.path.join(REPO, "results", "gate1_r1fix_20261203")
GATE1_VERDICT = os.path.join(GATE1, "gate1_verdict_v38.json")
COV_C0 = os.path.join(REPO, "results", "gate2_cov_eval_c0")
MAPS_META = os.path.join(REPO, "docs", "04-maps", "maps_meta.json")
PREREG = os.path.join(REPO, "docs", "02-plan", "gate2_prereg.json")
E1 = os.path.join(REPO, "results", "expl_training_progress_20261204")
E1_CSV = os.path.join(E1, "episodes.csv")
E1_MAPS = ["M1", "M4"]

MAPS = ["M1", "M2", "M3", "M4", "M5"]
ALGOS = ["dqn", "sac"]
TRAIN_SEEDS = [0, 1, 2, 3, 4]
EVAL_SEEDS = list(range(1000, 1300))
FINAL = "step_200000.pt"
GATE1_METHODS = ["random", "coverage_oracle", "coverage_greedy", "online_lawnmower",
                 "greedy_prob", "info_gain", "bayes_myopic"]

STYLE = {
    "font.family": "DejaVu Sans",
    "font.size": 8,
    "axes.titlesize": 9,
    "axes.labelsize": 8,
    "legend.fontsize": 7,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02,
}
INK = "0.10"
GRAY = "0.45"
LIGHT = "0.82"
HATCHES = ["", "///", "...", "\\\\\\", "xxx"]

MANIFEST = {"generated_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
            "command": "python scripts/paper_figures.py",
            "figures": []}


# ---------------------------------------------------------------- helpers
def _read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _count_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return sum(1 for _ in f) - 1


def _json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _save(fig, name):
    path = os.path.join(OUT_DIR, name)
    fig.savefig(path)
    png = path.replace(".pdf", ".png")
    fig.savefig(png)
    plt.close(fig)
    return path, png


def _add_manifest(fid, title, path, sources, rows_used, numbers):
    MANIFEST["figures"].append({
        "id": fid,
        "title": title,
        "file": os.path.relpath(path, REPO).replace("\\", "/"),
        "sources": [os.path.relpath(s, REPO).replace("\\", "/") for s in sources],
        "rows_used": rows_used,
        "numbers": numbers,
        "command": "python scripts/paper_figures.py",
    })


def _check_rows():
    """数据完整性断言：不符直接退出。"""
    problems = []
    for algo in ALGOS:
        for seed in TRAIN_SEEDS:
            p = os.path.join(GATE2, "C0__%s__s%d" % (algo, seed), "episodes.csv")
            n = _count_rows(p)
            if n != 3000:
                problems.append("%s: %d != 3000" % (p, n))
    for cond in ["F1a", "F1b"]:
        for algo in ALGOS:
            for seed in [0, 1, 2]:
                p = os.path.join(F1_TAG, "%s__%s__s%d" % (cond, algo, seed), "episodes.csv")
                n = _count_rows(p)
                if n != 3000:
                    problems.append("%s: %d != 3000" % (p, n))
    n1 = _count_rows(os.path.join(GATE1, "episodes.csv"))
    n1c = _count_rows(os.path.join(GATE1, "coverage_episodes.csv"))
    n2c = _count_rows(os.path.join(COV_C0, "episodes.csv"))
    if n1 != len(GATE1_METHODS) * len(MAPS) * 100:
        problems.append("gate1 episodes: %d" % n1)
    if n1c != 3 * len(MAPS) * 100:
        problems.append("gate1 coverage_episodes: %d" % n1c)
    if n2c != 3 * len(MAPS) * 300:
        problems.append("gate2_cov_eval_c0: %d" % n2c)
    if problems:
        raise SystemExit("数据行数断言失败:\n  " + "\n  ".join(problems))
    return {"gate1_episodes": n1, "gate1_coverage": n1c, "gate2_cov_eval": n2c}


def _final_rows(path):
    return [r for r in _read_csv(path) if r["method"].endswith(FINAL)]


def _rates_by_map(path, method, ckpt=FINAL):
    rows = [r for r in _read_csv(path) if r["method"] == method]
    out = {}
    for m in MAPS:
        sub = [r for r in rows if r["map"] == m]
        if not sub:
            continue
        out[m] = {
            "n": len(sub),
            "success": sum(int(r["success"]) for r in sub) / float(len(sub)),
            "censored": sum(int(r["censored"]) for r in sub) / float(len(sub)),
        }
    return out


# ---------------------------------------------------------------- fig 1
def fig1_protocol(env_cfg, obs_cfg, gate2_cfg, maps_cfg):
    side = 2 * int(env_cfg["obs_patch_radius"]) + 1
    g = int(obs_cfg.get("global_size", 7))
    dim_v1 = 4 * side * side + 4
    dim_f1 = 3 * side * side + 2 * g * g + 4
    n_actions = len(ACTION_ANGLES)
    sonar_r = int(env_cfg["sonar"]["max_range"])
    budget = float([r for r in gate2_cfg["runs"] if r["cond"] == "C0"][0]["energy"]["budget_mult"])
    n_maps = len(maps_cfg["maps"])

    fig, ax = plt.subplots(figsize=(7.0, 2.05))
    ax.set_xlim(0, 102)
    ax.set_ylim(0, 30)
    ax.axis("off")

    boxes = [
        ("Environment", ["%d maps (M1-M5)" % n_maps, "%d heading actions" % n_actions,
                         "1 cell / step"]),
        ("Observation", ["4 local %dx%d patches" % (side, side),
                         "v1 %d / frontier %d" % (dim_v1, dim_f1), "AUV pose (4)"]),
        ("Detection", ["deterministic or sampled", "Pd(d) curve / Pfa field",
                       "sonar range %d cells" % sonar_r]),
        ("Energy", ["straight 1.0 / turn 0.5", "per 45 deg; collision 1.0",
                    "budget %.1f x free cells" % budget]),
        ("Evaluation", ["%d maps x 300 eval seeds" % n_maps, "common random numbers",
                        "KM median TTF + censoring"]),
    ]
    w, h, y0 = 17.6, 15.0, 8.0
    xs = [1.0 + i * (w + 2.9) for i in range(len(boxes))]
    for i, (title, lines) in enumerate(boxes):
        x = xs[i]
        ax.add_patch(FancyBboxPatch((x, y0), w, h, boxstyle="round,pad=0.25,rounding_size=0.8",
                                    linewidth=0.8, edgecolor=INK, facecolor="white"))
        ax.text(x + w / 2.0, y0 + h - 2.3, title, ha="center", va="center",
                fontsize=7.4, fontweight="bold", color=INK)
        for j, line in enumerate(lines):
            ax.text(x + w / 2.0, y0 + h - 5.5 - j * 2.7, line, ha="center", va="center",
                    fontsize=5.9, color=INK)
        if i < len(boxes) - 1:
            ax.add_patch(FancyArrowPatch((x + w, y0 + h / 2.0), (xs[i + 1], y0 + h / 2.0),
                                         arrowstyle="-|>", mutation_scale=7, linewidth=0.8,
                                         color=INK))
    ax.text(50, 1.8, "local observation only; five evaluation maps share the same detector and energy protocol",
            ha="center", va="center", fontsize=5.9, color=GRAY)
    fig.subplots_adjust(0, 0, 1, 1)
    path, _ = _save(fig, "fig1_protocol.pdf")
    _add_manifest(
        "fig1", "Protocol overview", path,
        [os.path.join(REPO, "config", "maps.yaml"),
         os.path.join(REPO, "config", "env", "continuous_square.yaml"),
         os.path.join(REPO, "config", "suites", "gate2.yaml")],
        {"maps": n_maps},
        {"obs_dim_v1": dim_v1, "obs_dim_frontier": dim_f1, "actions": n_actions,
         "sonar_range": sonar_r, "budget_mult": budget})
    return path


# ---------------------------------------------------------------- fig 2
def fig2_maps(maps, maps_meta):
    fig, axes = plt.subplots(2, 3, figsize=(7.0, 4.65))
    for ax, mid in zip(axes.flat, MAPS):
        meta = maps_meta[mid]
        grid = maps[mid].grid
        rgb = np.ones(grid.shape + (3,), dtype=float)
        rgb[grid == 1] = 0.62
        ax.imshow(rgb, interpolation="nearest")
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values():
            s.set_linewidth(0.6)
        ax.set_title("%s  free=%d  L_cov=%.1f" % (mid, meta["free_cells"], meta["L_cov"]),
                     fontsize=7.4)
    ax = axes.flat[5]
    ax.axis("off")
    lines = ["free / obstacle / L_cov"]
    for mid in MAPS:
        m = maps_meta[mid]
        lines.append("%s  %d / %d / %.1f" % (mid, m["free_cells"], m["obstacle_cells"], m["L_cov"]))
    ax.text(0.02, 0.98, "\n".join(lines), ha="left", va="top", fontsize=6.8,
            color=INK, family="DejaVu Sans Mono")
    fig.subplots_adjust(wspace=0.08, hspace=0.18)
    path, _ = _save(fig, "fig2_maps.pdf")
    _add_manifest("fig2", "Evaluation maps M1-M5", path, [MAPS_META], {"maps": len(MAPS)},
                  {"free_cells": {m: maps_meta[m]["free_cells"] for m in MAPS},
                   "L_cov": {m: maps_meta[m]["L_cov"] for m in MAPS}})
    return path


# ---------------------------------------------------------------- fig 3
def _replay_dqn(maps, map_id, seed, train_seed=0):
    env = g3._build_env("C0", maps, map_id)
    ckpt = os.path.join(REPO, "experiments", "checkpoints", "gate2_C0__dqn__s%d" % train_seed, FINAL)
    cfg = dict(load_config(os.path.join(REPO, "config", "algo", "dqn.yaml")))
    cfg["seed"] = int(train_seed)
    agent = DQNAgent(g3.OBS_DIM, len(ACTION_ANGLES), cfg)
    agent.load(ckpt)
    trace, _ = g3._trace_episode(env, lambda o: agent.select_action(o, deterministic=True), seed)
    return env, trace


def _replay_greedy(maps, map_id, seed):
    env = g3._build_env("C0", maps, map_id)
    cfg = {"env": env, "map_obj": env.map,
           "action_angles": list(ACTION_ANGLES),
           "resolution": float(env.map.resolution),
           "map_length": float(env.map.length),
           "coverage_lookahead": 1}
    algo = CoverageGreedySearch(cfg)
    np.random.seed(int(seed))
    algo.reseed(int(seed))
    trace, _ = g3._trace_episode(env, algo.select_action, seed)
    return env, trace


def _expected_steps(path, method, map_id, seed):
    for r in _read_csv(path):
        if r["method"] == method and r["map"] == map_id and int(r["seed"]) == int(seed):
            return int(r["steps"])
    raise SystemExit("找不到回放对照行: %s %s %s %s" % (path, method, map_id, seed))


def _success(path, method, map_id, seed):
    for r in _read_csv(path):
        if r["method"] == method and r["map"] == map_id and int(r["seed"]) == int(seed):
            return int(r["success"])
    raise SystemExit("找不到成功标记: %s %s %s %s" % (path, method, map_id, seed))


def fig3_trajectories(maps):
    fig, axes = plt.subplots(2, 2, figsize=(7.0, 6.1))
    seed = EVAL_SEEDS[0]
    cases = [("M1", "greedy"), ("M1", "dqn"), ("M4", "greedy"), ("M4", "dqn")]
    numbers = {}
    rows_used = 0
    for ax, (map_id, who) in zip(axes.flat, cases):
        if who == "dqn":
            env, trace = _replay_dqn(maps, map_id, seed)
            method = "C0:dqn:%s" % FINAL
            src = os.path.join(GATE2, "C0__dqn__s0", "episodes.csv")
        else:
            env, trace = _replay_greedy(maps, map_id, seed)
            method = "coverage_greedy"
            src = os.path.join(COV_C0, "episodes.csv")
        rows_used += _count_rows(src)
        exp = _expected_steps(src, method, map_id, seed)
        if len(trace) != exp:
            raise SystemExit("回放步数不一致: %s %s %s 回放 %d != CSV %d"
                             % (map_id, who, seed, len(trace), exp))
        grid = env.map.grid
        rgb = np.ones(grid.shape + (3,), dtype=float)
        rgb[grid == 1] = 0.62
        ax.imshow(rgb, interpolation="nearest")
        cov = np.zeros(grid.shape + (4,), dtype=float)
        cover = env.info_map.coverage > 0
        cov[cover] = [0.55, 0.70, 0.85, 0.55]
        ax.imshow(cov, interpolation="nearest")
        rr = [t["row"] for t in trace]
        cc = [t["col"] for t in trace]
        ax.plot(cc, rr, "-", color=INK, linewidth=1.0)
        ax.plot(cc[0], rr[0], "o", markersize=3.6, markerfacecolor="white",
                markeredgecolor=INK, markeredgewidth=0.7)
        ax.plot(cc[-1], rr[-1], "X", markersize=4.4, color=INK)
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values():
            s.set_linewidth(0.6)
        ok = "success" if _success(src, method, map_id, seed) else "censored"
        ax.set_title("%s  %s  (%d steps, %s)" % (map_id, who, len(trace), ok), fontsize=7.4)
        numbers["%s_%s" % (map_id, who)] = {"steps": len(trace), "outcome": ok,
                                            "cells": len(set((t["row"], t["col"]) for t in trace))}
    from matplotlib.lines import Line2D
    handles = [Line2D([0], [0], color=INK, linewidth=1.0, label="path"),
               Line2D([0], [0], marker="o", color="none", markerfacecolor="white",
                      markeredgecolor=INK, markersize=3.6, label="start"),
               Line2D([0], [0], marker="X", color=INK, linestyle="none",
                      markersize=4.4, label="end")]
    axes[0, 0].legend(handles=handles, loc="lower left", fontsize=5.6, frameon=False,
                      handlelength=1.2, borderpad=0.2)
    fig.subplots_adjust(wspace=0.06, hspace=0.14)
    path, _ = _save(fig, "fig3_trajectories.pdf")
    _add_manifest("fig3", "Trajectory comparison on M1 and M4 (eval seed %d)" % seed, path,
                  [os.path.join(GATE2, "C0__dqn__s0", "episodes.csv"),
                   os.path.join(COV_C0, "episodes.csv")], {"csv_rows": rows_used},
                  numbers)
    return path


# ---------------------------------------------------------------- fig 4
def fig4_forest(summary):
    p1 = summary["primary"]["P1"]["by_map"]
    p2 = summary["primary"]["P2"]["by_map"]
    fig, ax = plt.subplots(figsize=(4.9, 3.2))
    ys = np.arange(len(MAPS))
    off = 0.16
    for k, (key, data, marker, ls) in enumerate([
            ("P1 DQN - greedy", p1, "o", "-"),
            ("P2 SAC - greedy", p2, "s", "--")]):
        med = [data[m]["median_delta"] for m in MAPS]
        lo = [data[m]["median_delta"] - data[m]["ci95"][0] for m in MAPS]
        hi = [data[m]["ci95"][1] - data[m]["median_delta"] for m in MAPS]
        ax.errorbar(med, ys + (k - 0.5) * off, xerr=[lo, hi], fmt=marker, color=INK if k == 0 else GRAY,
                    markerfacecolor="white" if k == 1 else INK, markersize=4, capsize=2,
                    linewidth=0.8, linestyle="none", label=key)
        for m, v in zip(MAPS, med):
            ax.plot([v], [ys[MAPS.index(m)] + (k - 0.5) * off], marker, color=INK if k == 0 else GRAY,
                    markerfacecolor="white" if k == 1 else INK, markersize=4)
    thr_rows = {}
    for i, m in enumerate(MAPS):
        ref20 = 0.20 * p1[m]["reference_median_ttf"]
        mde = p1[m]["mde_steps"]
        actual = max(ref20, mde)
        thr = p1[m]["threshold_steps"]
        if abs(actual - thr) > 1e-6:
            raise SystemExit("阈值定义不一致: %s actual=%.3f threshold_steps=%.3f" % (m, actual, thr))
        thr_rows[m] = {"mde": mde, "ref20": ref20, "actual": actual}
        ax.plot([mde, mde], [i - 0.36, i + 0.36], ":", color=INK, linewidth=0.8)
        ax.plot([ref20, ref20], [i - 0.36, i + 0.36], "--", color=GRAY, linewidth=0.7)
        ax.plot([actual, actual], [i - 0.28, i + 0.28], "-.", color="0.25", linewidth=1.0)
    ax.axvline(0, color=INK, linewidth=0.6)
    ax.set_yticks(ys)
    ax.set_yticklabels(MAPS)
    ax.set_xlabel("median $\\Delta$TTF (steps), positive = RL slower")
    from matplotlib.lines import Line2D
    handles = [Line2D([0], [0], marker="o", color=INK, linestyle="none", markersize=4, label="P1 DQN - greedy"),
               Line2D([0], [0], marker="s", color="none", markerfacecolor="white", markeredgecolor=GRAY,
                      markersize=4, label="P2 SAC - greedy"),
               Line2D([0], [0], color=INK, linestyle=":", linewidth=0.8, label="MDE (80% power)"),
               Line2D([0], [0], color=GRAY, linestyle="--", linewidth=0.7, label="20% x reference median"),
               Line2D([0], [0], color="0.25", linestyle="-.", linewidth=1.0, label="actual = max(MDE, 20%)")]
    ax.legend(handles=handles, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.30),
              ncol=3, fontsize=6.2, handlelength=1.6, columnspacing=1.0)
    ax.set_xlim(-5, 165)
    return fig, ax, thr_rows


def _censoring_counts(tag, cond, algo, map_id, ckpt_suffix=FINAL):
    per_seed = []
    for seed in TRAIN_SEEDS:
        path = os.path.join(tag, "%s__%s__s%d" % (cond, algo, seed), "episodes.csv")
        rows = [r for r in _read_csv(path) if r["method"] == "%s:%s:%s" % (cond, algo, ckpt_suffix)
                and r["map"] == map_id]
        per_seed.append((sum(int(r["censored"]) for r in rows), len(rows)))
    return per_seed


def fig4_forest_with_note(summary):
    fig, ax, thr_rows = fig4_forest(summary)
    cnt = _censoring_counts(GATE2, "C0", "dqn", "M5")
    total_c = sum(c for c, _ in cnt)
    total_n = sum(n for _, n in cnt)
    seed4_c, seed4_n = cnt[4]
    note = ("M5 censored: DQN %d/%d (seed 4)\npooled %d/%d (%.1f%%)"
            % (seed4_c, seed4_n, total_c, total_n, 100.0 * total_c / total_n))
    ax.text(0.98, 0.03, note, transform=ax.transAxes, fontsize=5.6, color=GRAY,
            va="bottom", ha="right")
    path, _ = _save(fig, "fig4_forest.pdf")
    nums = {"M5_censored_dqn": {"count": total_c, "n": total_n,
                                "per_run": [{"seed": s, "censored": c, "n": n}
                                            for s, (c, n) in zip(TRAIN_SEEDS, cnt)]},
            "delta": {m: {"P1": summary["primary"]["P1"]["by_map"][m]["median_delta"],
                          "P1_ci95": summary["primary"]["P1"]["by_map"][m]["ci95"],
                          "P2": summary["primary"]["P2"]["by_map"][m]["median_delta"],
                          "P2_ci95": summary["primary"]["P2"]["by_map"][m]["ci95"],
                          "threshold": summary["primary"]["P1"]["by_map"][m]["threshold_steps"]}
                      for m in MAPS},
            "thresholds": thr_rows}
    _add_manifest("fig4", "Main forest: CRN-paired Delta TTF by map (final checkpoint)", path,
                  [GATE2_SUMMARY,
                   os.path.join(GATE2, "C0__dqn__s0", "episodes.csv")],
                  {"summary_rows": 10, "P1_n_per_map": summary["primary"]["P1"]["by_map"]["M1"]["n"]},
                  nums)
    return path


# ---------------------------------------------------------------- fig 5
def fig5_failure_modes():
    rows = _read_csv(FAIL_MODES)
    cats = ["A_energy", "C_slow_success", "B_steps", "D_other"]
    keys = {"A_energy": "pct_A", "C_slow_success": "pct_C", "B_steps": "pct_B", "D_other": "pct_D"}
    colors = [INK, "0.55", "0.82", "white"]
    hatches = ["", "///", "...", "\\\\\\"]
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.9), sharey=True)
    numbers = {}
    for ax, algo in zip(axes, ALGOS):
        sub = [r for r in rows if r["cond"] == "C0" and r["algo"] == algo]
        sub = sorted(sub, key=lambda r: MAPS.index(r["map"]))
        bottom = np.zeros(len(sub))
        for i, cat in enumerate(cats):
            vals = np.array([float(r[keys[cat]]) for r in sub])
            ax.bar(np.arange(len(sub)), vals, bottom=bottom, width=0.64,
                   color=colors[i], edgecolor=INK, linewidth=0.35,
                   hatch=hatches[i], label=cat)
            bottom += vals
        ok = np.array([1.0 - float(r["pct_A"]) - float(r["pct_B"]) - float(r["pct_C"]) - float(r["pct_D"])
                       for r in sub])
        ax.bar(np.arange(len(sub)), ok, bottom=bottom, width=0.64, color="0.94",
               edgecolor=GRAY, linewidth=0.35, hatch="", label="OK")
        ax.set_xticks(np.arange(len(sub)))
        ax.set_xticklabels([r["map"] for r in sub])
        ax.set_title(algo.upper(), fontsize=8)
        ax.set_ylim(0, 1.0)
        if algo == "dqn":
            ax.set_ylabel("fraction of episodes")
        numbers[algo] = {r["map"]: {c: float(r[keys[c]]) for c in cats} for r in sub}
    from matplotlib.patches import Patch
    handles = [Patch(facecolor=colors[i], edgecolor=INK, hatch=hatches[i], label=cats[i])
               for i in range(len(cats))] + [Patch(facecolor="0.94", edgecolor=GRAY, label="OK")]
    axes[1].legend(handles=handles, frameon=False, ncol=5, loc="upper center",
                   bbox_to_anchor=(-0.18, 1.33), fontsize=6.0, handlelength=1.2,
                   columnspacing=0.8)
    fig.subplots_adjust(wspace=0.08)
    path, _ = _save(fig, "fig5_failure_modes.pdf")
    _add_manifest("fig5", "Failure-mode composition (C0, final, 1500 episodes per map/algorithm)", path,
                  [FAIL_MODES], {"rows": len(rows)}, numbers)
    return path


# ---------------------------------------------------------------- fig 6
def _arm_rates(tag, cond, algo, map_id, seeds):
    n = s = c = 0
    for sd in seeds:
        path = os.path.join(tag, "%s__%s__s%d" % (cond, algo, sd), "episodes.csv")
        method = "%s:%s:%s" % (cond, algo, FINAL)
        for r in _read_csv(path):
            if r["method"] == method and r["map"] == map_id:
                n += 1
                s += int(r["success"])
                c += int(r["censored"])
    return s / float(n), c / float(n), n


def fig6_f1_vs_c0():
    methods = [("C0", "C0", GATE2, TRAIN_SEEDS[:3]),
               ("F1a", "F1a", F1_TAG, [0, 1, 2]),
               ("F1b", "F1b", F1_TAG, [0, 1, 2])]
    colors = [INK, GRAY, "0.72"]
    hatches = ["", "///", "..."]
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.0), sharey=True)
    numbers = {}
    for ax, algo in zip(axes, ALGOS):
        xs = [0, 1, 2, 3]
        labels = ["M4\nsuccess", "M4\ncensored", "M5\nsuccess", "M5\ncensored"]
        for j, (label, cond, tag, seeds) in enumerate(methods):
            for k, map_id in enumerate(["M4", "M5"]):
                succ, cens, n = _arm_rates(tag, cond, algo, map_id, seeds)
                x0 = 2 * k
                ax.bar(x0 + (j - 1) * 0.26, succ, width=0.23, color=colors[j],
                       edgecolor="white", linewidth=0.3, hatch=hatches[j])
                ax.bar(x0 + 1 + (j - 1) * 0.26, cens, width=0.23, color=colors[j],
                       edgecolor="white", linewidth=0.3, hatch=hatches[j], alpha=0.42)
                numbers.setdefault(algo, {}).setdefault(label, {})[map_id] = {
                    "success": succ, "censored": cens, "n": n, "train_seeds": seeds,
                    "seed0": _arm_rates(tag, cond, algo, map_id, [0]),
                }
        ax.set_xticks(xs)
        ax.set_xticklabels(labels, fontsize=6.2)
        ax.set_ylim(0, 1.0)
        ax.axvline(1.5, color=LIGHT, linewidth=0.6)
        ax.set_title(algo.upper(), fontsize=8)
        if algo == "dqn":
            ax.set_ylabel("rate")
        s0_c0 = _arm_rates(GATE2, "C0", algo, "M4", [0])[0]
        s0_f1 = _arm_rates(F1_TAG, "F1a", algo, "M4", [0])[0]
        ax.text(0.02, 0.98, "M4, seed 0: C0 %.2f / F1a %.2f" % (s0_c0, s0_f1),
                transform=ax.transAxes, fontsize=5.4, color=GRAY, va="top")
    from matplotlib.patches import Patch
    handles = [Patch(facecolor=colors[i], edgecolor="white", hatch=hatches[i], label=m[0])
               for i, m in enumerate(methods)]
    axes[1].legend(handles=handles, frameon=False, ncol=3, loc="upper center",
                   bbox_to_anchor=(-0.18, 1.24), fontsize=6.6, handlelength=1.4)
    fig.text(0.5, -0.02, "solid = success, faded = censoring; C0 uses matched train seeds 0-2",
             ha="center", fontsize=5.8, color=GRAY)
    fig.subplots_adjust(wspace=0.08)
    path, _ = _save(fig, "fig6_f1_vs_c0.pdf")
    _add_manifest("fig6", "Absolute success and censoring rates: C0 vs F1 on M4/M5", path,
                  [os.path.join(GATE2, "C0__dqn__s0", "episodes.csv"),
                   os.path.join(F1_TAG, "F1a__dqn__s0", "episodes.csv"),
                   os.path.join(F1_TAG, "F1b__dqn__s0", "episodes.csv")],
                  {"note": "C0 matched to train seeds 0-2; n=900 per bar (3 x 300 eval seeds)"},
                  numbers)
    return path


# ---------------------------------------------------------------- fig 7
def fig7_mde(verdict, prereg):
    c1a = verdict["detail"]["criterion1a_prime"]["maps"]
    fig, ax = plt.subplots(figsize=(3.6, 2.7))
    x = np.arange(len(MAPS))
    mde = [m["mde_300"] for m in c1a]
    thr = [m["threshold_20pct"] for m in c1a]
    ax.bar(x - 0.18, mde, width=0.34, color=INK, edgecolor="white", label="MDE (80% power)")
    ax.bar(x + 0.18, thr, width=0.34, color="white", edgecolor=INK, hatch="///",
           label="20% x reference median")
    for i in range(len(MAPS)):
        ax.text(x[i], max(mde[i], thr[i]) + 0.4, "%.1f/%.1f" % (mde[i], thr[i]),
                ha="center", fontsize=6.2, color=INK)
    ax.set_xticks(x)
    ax.set_xticklabels(MAPS)
    ax.set_ylabel("steps")
    ax.set_ylim(0, max(max(mde), max(thr)) * 1.3)
    ax.legend(frameon=False, fontsize=6.2, loc="upper left")
    path, _ = _save(fig, "fig7_mde.pdf")
    _add_manifest("fig7", "Gate 1 power: per-map MDE vs 20% x reference median", path,
                  [GATE1_VERDICT, PREREG],
                  {"maps": len(MAPS)},
                  {m["map"]: {"mde_300": m["mde_300"], "threshold_20pct": m["threshold_20pct"],
                              "oracle_median": m["oracle_median_steps"], "sd": m["sd"],
                              "n_pairs": m["n_pairs"]} for m in c1a})
    return path


# ---------------------------------------------------------------- fig A1
def _pooled_censoring(tag, cond, map_id, algos=ALGOS, seeds=TRAIN_SEEDS):
    n = c = 0
    for algo in algos:
        for sd in seeds:
            path = os.path.join(tag, "%s__%s__s%d" % (cond, algo, sd), "episodes.csv")
            method = "%s:%s:%s" % (cond, algo, FINAL)
            for r in _read_csv(path):
                if r["method"] == method and r["map"] == map_id:
                    n += 1
                    c += int(r["censored"])
    return c, n


def figA1_p5_energy(summary):
    p5 = summary["primary"]["P5"]["by_map"]
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.7),
                             gridspec_kw={"width_ratios": [1.25, 1.0]})
    ax = axes[0]
    ys = np.arange(len(MAPS))
    med = [p5[m]["median_delta"] for m in MAPS]
    lo = [p5[m]["median_delta"] - p5[m]["ci95"][0] for m in MAPS]
    hi = [p5[m]["ci95"][1] - p5[m]["median_delta"] for m in MAPS]
    ax.axvline(0, color=GRAY, linewidth=0.6)
    ax.errorbar(med, ys, xerr=[lo, hi], fmt="o", color=INK, markersize=4, capsize=2,
                linewidth=0.8, linestyle="none")
    ax.set_yticks(ys)
    ax.set_yticklabels(MAPS)
    ax.set_xlabel("median $\\Delta$TTF (steps), $C4_{1.5}$ - C0")
    ax.set_xlim(-80, 12)
    c0 = [_pooled_censoring(GATE2, "C0", m) for m in MAPS]
    c4 = [_pooled_censoring(GATE2, "C4_1.5", m) for m in MAPS]
    r0 = [c / float(n) for c, n in c0]
    r4 = [c / float(n) for c, n in c4]
    ax.annotate("M5 = %.0f:\ncensoring %.1f%% vs %.1f%%"
                % (p5["M5"]["median_delta"], 100.0 * r4[-1], 100.0 * r0[-1]),
                xy=(p5["M5"]["median_delta"], ys[-1]), xytext=(-58, ys[-1] - 0.75),
                fontsize=5.6, color=GRAY,
                arrowprops=dict(arrowstyle="-", color=GRAY, linewidth=0.5))

    ax = axes[1]
    w = 0.36
    xs = np.arange(len(MAPS))
    ax.bar(xs - w / 2, r0, width=w, color="white", edgecolor=INK, hatch="///", linewidth=0.5,
           label="C0 (2.5x)")
    ax.bar(xs + w / 2, r4, width=w, color=INK, edgecolor=INK, linewidth=0.5,
           label="$C4_{1.5}$ (1.5x)")
    ax.set_xticks(xs)
    ax.set_xticklabels(MAPS)
    ax.set_ylim(0, 1.0)
    ax.set_ylabel("censoring rate")
    ax.legend(frameon=False, fontsize=6.0, loc="upper left", handlelength=1.2)
    fig.subplots_adjust(wspace=0.30)
    path, _ = _save(fig, "figA1_p5_energy.pdf")
    nums = {}
    for i, m in enumerate(MAPS):
        nums[m] = {"median_delta": p5[m]["median_delta"], "ci95": p5[m]["ci95"],
                   "censoring_c0": r0[i], "censoring_c4_1_5": r4[i],
                   "n_c0": c0[i][1], "n_c4_1_5": c4[i][1]}
    _add_manifest("figA1", "Appendix: P5 energy-budget contrast (C4_1.5 vs C0) and censoring", path,
                  [GATE2_SUMMARY,
                   os.path.join(GATE2, "C0__dqn__s0", "episodes.csv"),
                   os.path.join(GATE2, "C4_1.5__dqn__s0", "episodes.csv")],
                  {"n_per_map_arm": c0[0][1]}, nums)
    return path


# ---------------------------------------------------------------- fig A2
def figA2_training_progress():
    """E1 training-progress curves: KM median TTF vs checkpoint.

    Data grid actually present in results/: 4 checkpoints
    (20k/60k/100k/200k) x maps M1/M4 x 300 eval seeds, from
    results/expl_training_progress_20261204/episodes.csv.  No per-20k
    (40k..180k) and no M2/M3/M5 checkpoint evals exist in results/ or
    experiments/logs; the gap is recorded in the manifest and the
    experimenter record instead of inventing points.
    """
    from matplotlib.lines import Line2D
    rows = _read_csv(E1_CSV)
    if len(rows) != 4800:
        raise SystemExit("E1 rows=%d, expected 4800" % len(rows))
    steps = sorted({int(r["method"].split("step_")[1]) for r in rows})
    fig, axes = plt.subplots(1, len(E1_MAPS), figsize=(7.2, 2.55), sharey=True)
    numbers = {}
    for ax, mid in zip(axes, E1_MAPS):
        numbers[mid] = {}
        for algo, marker, ls, color in [("dqn", "o", "-", INK), ("sac", "s", "--", GRAY)]:
            med, cens = [], []
            for st in steps:
                sub = [r for r in rows if r["map"] == mid
                       and r["method"] == "%s:step_%d" % (algo, st)]
                if len(sub) != 300:
                    raise SystemExit("E1 %s %s step %d: %d rows" % (mid, algo, st, len(sub)))
                ev = [int(r["success"]) for r in sub]
                med.append(km_median([float(r["steps"]) for r in sub], ev))
                cens.append(1.0 - float(sum(ev)) / len(ev))
            ax.plot([s / 1000.0 for s in steps], med, marker=marker, linestyle=ls,
                    color=color, markersize=3.5, linewidth=0.9, label=algo.upper())
            numbers[mid][algo] = [
                {"step": int(st), "km_median_ttf": med[i], "censoring_rate": cens[i],
                 "n": 300} for i, st in enumerate(steps)]
        ax.set_title(mid)
        ax.set_xlabel("training steps (k)")
        ax.set_xlim(0, 205)
        ax.grid(axis="y", color="0.85", linewidth=0.4)
    axes[0].set_ylabel("KM median TTF (steps)")
    handles = [Line2D([0], [0], marker="o", color=INK, linestyle="-", markersize=3.5, label="DQN"),
               Line2D([0], [0], marker="s", color=GRAY, linestyle="--", markersize=3.5, label="SAC")]
    axes[0].legend(handles=handles, frameon=False, loc="upper right", fontsize=6.0)
    fig.text(0.5, 0.005,
             "E1 grid: 4 checkpoints (20k/60k/100k/200k) x M1/M4, 300 eval seeds each; "
             "per-20k and M2/M3/M5 checkpoint evals are not present in results/.",
             ha="center", va="bottom", fontsize=5.4, color=GRAY)
    fig.subplots_adjust(bottom=0.24, wspace=0.18)
    path, _ = _save(fig, "figA2_training_progress.pdf")
    _add_manifest("figA2", "Appendix: E1 training-progress curves (KM median TTF vs checkpoint)",
                  path, [E1_CSV],
                  {"n_episodes": len(rows), "checkpoints": [int(s) for s in steps],
                   "maps": list(E1_MAPS),
                   "missing_grid": "per-20k checkpoints 40k..180k and maps M2/M3/M5 absent from results/"},
                  numbers)
    return path


# ---------------------------------------------------------------- main
def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--figs", default="", help="逗号分隔的子集，如 fig4,figA1；缺省为全部")
    args = ap.parse_args()
    wanted = [x.strip() for x in args.figs.split(",") if x.strip()]
    order = ["fig1", "fig2", "fig3", "fig4", "fig5", "fig6", "fig7", "figA1", "figA2"]
    for w in wanted:
        if w not in order:
            raise SystemExit("未知图 id: %s（可选 %s）" % (w, ",".join(order)))
    rebuild = set(wanted) if wanted else set(order)

    os.makedirs(OUT_DIR, exist_ok=True)
    plt.rcParams.update(STYLE)
    rows = _check_rows()
    manifest_path = os.path.join(OUT_DIR, "manifest.json")
    if os.path.exists(manifest_path):
        old = _json(manifest_path)
        MANIFEST["figures"] = [f for f in old.get("figures", []) if f["id"] not in rebuild]
    env_cfg = load_config(os.path.join(REPO, "config", "env", "continuous_square.yaml"))
    obs_cfg = env_cfg.get("obs", {})
    gate2_cfg = load_config(os.path.join(REPO, "config", "suites", "gate2.yaml"))
    maps_cfg = load_config(os.path.join(REPO, "config", "maps.yaml"))
    maps_meta = _json(MAPS_META)
    maps = build_all_maps(maps_cfg)
    summary = _json(GATE2_SUMMARY)
    verdict = _json(GATE1_VERDICT)
    prereg = _json(PREREG)

    builders = {
        "fig1": lambda: fig1_protocol(env_cfg, obs_cfg, gate2_cfg, maps_cfg),
        "fig2": lambda: fig2_maps(maps, maps_meta),
        "fig3": lambda: fig3_trajectories(maps),
        "fig4": lambda: fig4_forest_with_note(summary),
        "fig5": lambda: fig5_failure_modes(),
        "fig6": lambda: fig6_f1_vs_c0(),
        "fig7": lambda: fig7_mde(verdict, prereg),
        "figA1": lambda: figA1_p5_energy(summary),
        "figA2": lambda: figA2_training_progress(),
    }
    made = []
    for fid in order:
        if fid in rebuild:
            made.append(builders[fid]())
    MANIFEST["figures"].sort(key=lambda f: order.index(f["id"]))
    MANIFEST["data_checks"] = rows
    MANIFEST["style"] = {"pdf_fonttype": 42, "dpi_equiv": 300,
                         "grayscale_safe": "line style + marker + hatch"}
    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(MANIFEST, fh, ensure_ascii=False, indent=2)
    for p in made:
        print("[fig] %s" % os.path.relpath(p, REPO))
    print("[manifest] paper/figures/manifest.json")


if __name__ == "__main__":
    main()
