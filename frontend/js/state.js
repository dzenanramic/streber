// Local lookup (not utils/dom.js) so state.js stays a leaf module:
// utils/dom.js imports state for toast(), and this module runs $() at load.
const $ = (id) => document.getElementById(id);
export const state = {
  busy: false, waitCycle: null, toastTimer: null, history: [],
  cards: [], idx: 0, lastFocus: null,
  mediaRecorder: null, recChunks: [], recStream: null,
};
try { state.history = JSON.parse(localStorage.getItem("razgovor") || "[]"); } catch { state.history = []; }
if (!Array.isArray(state.history)) state.history = [];
export const transcript = $("transcript"), welcome = $("welcome"), input = $("input"),
  sendBtn = $("sendBtn"), themeBtn = $("themeBtn"),
  menuBtn = $("menuBtn"), menu = $("menu"),
  createFlashBtn = $("createFlashCardsBtn"), getFlashBtn = $("startFlashBtn"),
  toastEl = $("toast");
export const overlay = $("overlay"), modal = $("fcModal");
export const answerEls = { box: $("fcUserAnswer"), verdict: $("fcVerdict"), recordInfo: $("fcRecordInfo"), record: $("fcRecord"), check: $("fcCheck") };
