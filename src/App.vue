<script setup>
import { computed, nextTick, onMounted, ref, watch } from "vue";

const storageKey = "todo-list-items";
const filters = [
  { label: "全部", value: "all" },
  { label: "未完成", value: "active" },
  { label: "已完成", value: "completed" },
];

const todoInput = ref("");
const todoInputRef = ref(null);
const todos = ref(loadTodos());
const currentFilter = ref("all");
const todayLabel = new Intl.DateTimeFormat("zh-CN", {
  year: "numeric",
  month: "long",
  day: "numeric",
  weekday: "long",
}).format(new Date());

const totalCount = computed(() => todos.value.length);
const completedCount = computed(() => todos.value.filter((todo) => todo.completed).length);
const activeCount = computed(() => totalCount.value - completedCount.value);
const completionRate = computed(() => (
  totalCount.value ? Math.round((completedCount.value / totalCount.value) * 100) : 0
));

const filteredTodos = computed(() => todos.value.filter((todo) => {
  if (currentFilter.value === "active") {
    return !todo.completed;
  }

  if (currentFilter.value === "completed") {
    return todo.completed;
  }

  return true;
}));

const statusLabel = computed(() => {
  if (!totalCount.value) {
    return "准备开工";
  }

  if (!activeCount.value) {
    return "全部完成";
  }

  if (!completedCount.value) {
    return "专注推进中";
  }

  return "稳步完成中";
});

const boardNote = computed(() => {
  if (!totalCount.value) {
    return "先加一条任务，让今天开始滚动起来。";
  }

  if (!activeCount.value) {
    return "今天的事项已经清空得很漂亮。";
  }

  if (!completedCount.value) {
    return `还有 ${activeCount.value} 条任务在推进，继续保持。`;
  }

  return `已完成 ${completedCount.value} 条，还有 ${activeCount.value} 条待处理。`;
});

const emptyStateMessage = computed(() => {
  if (!totalCount.value) {
    return "列表还是空的，先把最重要的一件事写下来。";
  }

  if (currentFilter.value === "active") {
    return "没有未完成任务了，节奏很不错。";
  }

  if (currentFilter.value === "completed") {
    return "还没有已完成的事项，做完一条就会出现在这里。";
  }

  return "当前筛选下没有任务。";
});

watch(todos, persistTodos, { deep: true });

function loadTodos() {
  try {
    const saved = window.localStorage.getItem(storageKey);
    return saved ? JSON.parse(saved) : [];
  } catch {
    return [];
  }
}

function persistTodos() {
  window.localStorage.setItem(storageKey, JSON.stringify(todos.value));
}

async function addTodo() {
  const value = todoInput.value.trim();

  if (!value) {
    todoInputRef.value?.focus();
    return;
  }

  todos.value = [
    {
      id: crypto.randomUUID(),
      text: value,
      completed: false,
      createdAt: new Date().toISOString(),
    },
    ...todos.value,
  ];

  todoInput.value = "";
  await nextTick();
  todoInputRef.value?.focus();
}

function setFilter(value) {
  currentFilter.value = value;
}

function toggleTodo(id) {
  todos.value = todos.value.map((todo) => (
    todo.id === id
      ? { ...todo, completed: !todo.completed }
      : todo
  ));
}

function deleteTodo(id) {
  todos.value = todos.value.filter((todo) => todo.id !== id);
}

function clearCompleted() {
  if (!completedCount.value) {
    return;
  }

  todos.value = todos.value.filter((todo) => !todo.completed);
}

function formatDateTime(value) {
  return new Intl.DateTimeFormat("zh-CN", {
    month: "numeric",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  }).format(new Date(value));
}

function setupRevealAnimation() {
  const revealItems = document.querySelectorAll(".reveal");

  if ("IntersectionObserver" in window && revealItems.length) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) {
            return;
          }

          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        });
      },
      {
        threshold: 0.16,
        rootMargin: "0px 0px -30px 0px",
      },
    );

    revealItems.forEach((item) => observer.observe(item));
    return;
  }

  revealItems.forEach((item) => item.classList.add("is-visible"));
}

onMounted(setupRevealAnimation);
</script>

<template>
  <div class="page-shell">
    <header class="hero reveal">
      <div class="hero-copy">
        <p class="eyebrow">FOCUS MODE</p>
        <h1>把今天要做的事，整理成一个真正会推动进度的列表。</h1>
        <p class="hero-text">
          快速记录，清晰筛选，完成即刻反馈。这个页面会自动保存你的待办事项，
          让它在刷新之后也还稳稳地待在这里。
        </p>
        <div class="hero-meta">
          <div class="meta-card">
            <span>今日日期</span>
            <strong>{{ todayLabel }}</strong>
          </div>
          <div class="meta-card">
            <span>当前状态</span>
            <strong>{{ statusLabel }}</strong>
          </div>
        </div>
      </div>

      <aside class="hero-panel reveal">
        <p class="panel-kicker">Quick Add</p>
        <form class="todo-form" @submit.prevent="addTodo">
          <label class="input-wrap" for="todoInput">
            <span class="sr-only">输入待办事项</span>
            <input
              id="todoInput"
              ref="todoInputRef"
              v-model="todoInput"
              name="todo"
              type="text"
              maxlength="120"
              placeholder="例如：完成首页改版、回邮件、跑一次测试"
              autocomplete="off"
            >
          </label>
          <button class="button button-primary" type="submit">添加事项</button>
        </form>
        <p class="helper-text">按回车也可以快速添加。</p>
      </aside>
    </header>

    <main class="dashboard">
      <section class="overview reveal" aria-label="任务概览">
        <article class="stat-card">
          <span>全部任务</span>
          <strong>{{ totalCount }}</strong>
        </article>
        <article class="stat-card">
          <span>进行中</span>
          <strong>{{ activeCount }}</strong>
        </article>
        <article class="stat-card">
          <span>已完成</span>
          <strong>{{ completedCount }}</strong>
        </article>
        <article class="stat-card accent-card">
          <span>完成率</span>
          <strong>{{ completionRate }}%</strong>
        </article>
      </section>

      <section class="board reveal">
        <div class="board-head">
          <div>
            <p class="eyebrow">TASK BOARD</p>
            <h2>你的 Todo List</h2>
          </div>
          <div class="filters" role="tablist" aria-label="任务筛选">
            <button
              v-for="filter in filters"
              :key="filter.value"
              class="filter-chip"
              :class="{ 'is-active': currentFilter === filter.value }"
              type="button"
              role="tab"
              :aria-selected="currentFilter === filter.value"
              @click="setFilter(filter.value)"
            >
              {{ filter.label }}
            </button>
          </div>
        </div>

        <div class="board-toolbar">
          <p class="board-note">{{ boardNote }}</p>
          <button
            class="button button-secondary"
            type="button"
            :disabled="completedCount === 0"
            @click="clearCompleted"
          >
            清除已完成
          </button>
        </div>

        <ul class="todo-list" aria-live="polite">
          <li v-if="!filteredTodos.length" class="empty-state">
            {{ emptyStateMessage }}
          </li>

          <template v-else>
            <li
              v-for="todo in filteredTodos"
              :key="todo.id"
              class="todo-item"
              :class="{ 'is-completed': todo.completed }"
            >
            <label class="todo-toggle">
              <input
                class="todo-checkbox"
                type="checkbox"
                :checked="todo.completed"
                @change="toggleTodo(todo.id)"
              >
              <span class="todo-checkmark" aria-hidden="true"></span>
            </label>
            <div class="todo-content">
              <p class="todo-text">{{ todo.text }}</p>
              <span class="todo-time">创建于 {{ formatDateTime(todo.createdAt) }}</span>
            </div>
            <button
              class="todo-delete"
              type="button"
              aria-label="删除事项"
              @click="deleteTodo(todo.id)"
            >
              删除
            </button>
            </li>
          </template>
        </ul>
      </section>
    </main>
  </div>
</template>
