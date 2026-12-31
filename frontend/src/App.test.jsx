import { createElement } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { describe, expect, it } from 'vitest';
import App from './App';

describe('simulator app', () => {
    it('renders the simulator title and simulation controls', () => {
        const html = renderToStaticMarkup(createElement(App));

        expect(html).toContain('Internet Packet Flow Simulator');
        expect(html).toContain('Simulate');
    });
});
