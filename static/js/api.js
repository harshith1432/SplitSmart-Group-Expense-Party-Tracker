const api = {
    baseUrl: '/api',

    async request(path, options = {}) {
        const response = await fetch(`${this.baseUrl}${path}`, {
            ...options,
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            }
        });
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'API Request failed');
        }
        return response.json();
    },

    getGroups() {
        return this.request('/groups');
    },

    getGroupDetails(id) {
        return this.request(`/groups/${id}`);
    },

    createGroup(name) {
        return this.request('/groups', {
            method: 'POST',
            body: JSON.stringify({ name })
        });
    },

    addMember(groupId, name) {
        return this.request(`/groups/${groupId}/members`, {
            method: 'POST',
            body: JSON.stringify({ name })
        });
    },

    deleteMember(memberId) {
        return this.request(`/members/${memberId}`, {
            method: 'DELETE'
        });
    },

    getMemberActivity(memberId) {
        return this.request(`/members/${memberId}/activity`);
    },

    addContribution(memberId, amount) {
        return this.request('/contributions', {
            method: 'POST',
            body: JSON.stringify({ member_id: memberId, amount })
        });
    },

    getWallet(groupId) {
        return this.request(`/groups/${groupId}/wallet`);
    },

    addExpense(groupId, data) {
        return this.request(`/groups/${groupId}/expenses`, {
            method: 'POST',
            body: JSON.stringify(data)
        });
    },

    getExpenses(groupId) {
        return this.request(`/groups/${groupId}/expenses`);
    },

    getBalances(groupId) {
        return this.request(`/groups/${groupId}/balances`);
    }
};
