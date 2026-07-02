import { createStore } from 'vuex'
import request from '@/util/request'

const tabs = {
  namespaced: true,
  state: {
    openedTabs: [
      { id: 'home', name: '首页', closable: false }
    ],
    activeTab: 'home'
  },
  mutations: {
    ADD_TAB(state, tab) {
      const exists = state.openedTabs.find(t => t.id === tab.id)
      if (!exists) {
        state.openedTabs.push(tab)
      }
      state.activeTab = tab.id
    },
    REMOVE_TAB(state, id) {
      const index = state.openedTabs.findIndex(t => t.id === id)
      if (index === -1) return
      state.openedTabs.splice(index, 1)
      if (state.activeTab === id) {
        state.activeTab = state.openedTabs.length
          ? state.openedTabs[Math.min(index, state.openedTabs.length - 1)].id
          : 'home'
      }
    },
    SET_ACTIVE_TAB(state, id) {
      state.activeTab = id
    }
  },
  actions: {
    addTab({ commit, state }, tab) {
      commit('ADD_TAB', { id: tab.id, name: tab.name, closable: true })
    },
    removeTab({ commit }, id) {
      commit('REMOVE_TAB', id)
    },
    setActiveTab({ commit }, id) {
      commit('SET_ACTIVE_TAB', id)
    }
  }
}

export default createStore({
  modules: {
    tabs
  },
  state: {
    menuCollapsed: false,
    menuList: JSON.parse(localStorage.getItem('menu') || '[]')
  },
  getters: {
  },
  mutations: {
    TOGGLE_MENU(state) {
      state.menuCollapsed = !state.menuCollapsed
    },
    SET_MENU_COLLAPSED(state, val) {
      state.menuCollapsed = val
    },
    SET_MENU(state, menu) {
      state.menuList = menu
      localStorage.setItem('menu', JSON.stringify(menu))
    }
  },
  actions: {
    toggleMenu({ commit }) {
      commit('TOGGLE_MENU')
    },
    async refreshMenu({ commit }) {
      const roleId = localStorage.getItem('role_id')
      if (!roleId) return
      try {
        const res = await request.get('/role/refresh/', { params: { role_id: roleId } })
        if (res.data) {
          commit('SET_MENU', res.data)
        }
      } catch (err) {
        // ignore
      }
    }
  }
})
