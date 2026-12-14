import js from '@eslint/js';
import globals from 'globals';
import tseslint from 'typescript-eslint';
import pluginVue from 'eslint-plugin-vue';
import vueParser from 'vue-eslint-parser';

/**
 * ESLint v9 Flat Config — SIGC-CUSCO (UNSAAC · Ing. de Software · Lab 12)
 * Estándar de Código Limpio (Clean Code) y Análisis Estático para TypeScript + Vue 3 (Inertia.js)
 */
export default tseslint.config(
    {
        ignores: [
            '**/node_modules/**',
            '**/vendor/**',
            '**/public/**',
            '**/storage/**',
            '**/bootstrap/cache/**',
            '**/bootstrap/ssr/**',
            '**/herramientas/**',
            '**/evidencias/**',
            '**/img/**',
            '**/latex/**',
            '**/scripts/**',
            '**/COMMITS - */**',
            '**/graphify-out/**',
            '**/resources/js/actions/**',
            '**/resources/js/routes/**',
            '**/resources/js/wayfinder/**',
            '**/resources/js/components/ui/**',
            '**/*.d.ts',
        ],
    },
    js.configs.recommended,
    ...tseslint.configs.recommended,
    ...pluginVue.configs['flat/recommended'],
    {
        files: ['**/*.{ts,mts,tsx,vue}'],
        languageOptions: {
            ecmaVersion: 'latest',
            sourceType: 'module',
            globals: {
                ...globals.browser,
                ...globals.node,
            },
            parser: vueParser,
            parserOptions: {
                parser: tseslint.parser,
                extraFileExtensions: ['.vue'],
                ecmaVersion: 'latest',
                sourceType: 'module',
            },
        },
        rules: {
            // 1. Modularidad, cohesión y límites de extensión (Clean Code - Archivos y funciones acotadas)
            'max-lines': [
                'error',
                { max: 900, skipBlankLines: true, skipComments: true },
            ],
            'max-lines-per-function': [
                'warn',
                { max: 80, skipBlankLines: true, skipComments: true, IIFEs: true },
            ],
            complexity: ['warn', { max: 16 }],
            'max-depth': ['error', { max: 3 }],

            // 2. Nomenclatura expresiva y prohibición de abreviaturas ambiguas (Clean Code - Nombres con intención)
            'id-length': [
                'warn',
                {
                    min: 2,
                    properties: 'never',
                    exceptions: ['_', 'i', 'j', 'k', 'x', 'y', 'e', 't', 'v'],
                },
            ],
            'id-denylist': ['warn', 'str', 'tmp', 'val', 'arr', 'obj'],

            // 3. Estructura de bloques, inmutabilidad e igualdad estricta
            curly: ['error', 'multi-line'],
            'no-var': 'error',
            'prefer-const': ['error', { destructuring: 'all' }],
            eqeqeq: ['error', 'always', { null: 'ignore' }],

            // 4. Tipado estricto en TypeScript y contratos limpios sin 'any' ni casteos de unión sobre 'unknown'
            '@typescript-eslint/no-explicit-any': 'error',
            '@typescript-eslint/no-unused-vars': [
                'warn',
                { argsIgnorePattern: '^_', varsIgnorePattern: '^_' },
            ],
            'no-duplicate-imports': 'error',
            'no-restricted-syntax': [
                'warn',
                {
                    selector: 'TSAsExpression > TSUnionType',
                    message:
                        'Avoid manual union type assertions (as T | null); parameterize generic return types directly (e.g., postJson<T>()).',
                },
            ],

            // 5. Higiene de propiedades, accesibilidad ARIA y limpieza en plantillas Vue 3 / Inertia.js
            'vue/no-unused-properties': [
                'warn',
                { groups: ['props', 'data', 'computed', 'methods', 'setup'] },
            ],
            'vue/no-restricted-syntax': [
                'warn',
                {
                    selector: "VElement[name='dialogcontent'] VElement[name='h3']",
                    message:
                        'Use accessible <DialogTitle> inside <DialogContent> instead of raw <h3> heading (ARIA/WCAG).',
                },
                {
                    selector:
                        "VAttribute[directive=true] CallExpression[callee.name='emit'] > LogicalExpression",
                    message:
                        'Extract inline logical fallback expressions inside template emit() into a cohesive helper function (Clean Code / DRY).',
                },
            ],

            // 6. Compatibilidad con oxfmt (Vite+), SVG QR firmados en servidor y props snake_case de Laravel/Inertia
            'vue/no-v-html': 'off',
            'vue/prop-name-casing': 'off',
            'vue/multi-word-component-names': 'off',
            'vue/max-attributes-per-line': 'off',
            'vue/singleline-html-element-content-newline': 'off',
            'vue/multiline-html-element-content-newline': 'off',
            'vue/html-closing-bracket-newline': 'off',
            'vue/first-attribute-linebreak': 'off',
            'vue/attributes-order': 'off',
            'vue/html-indent': 'off',
            'vue/html-self-closing': 'off',
        },
    },
    {
        files: ['**/*.ts'],
        rules: {
            'max-lines': [
                'warn',
                { max: 180, skipBlankLines: true, skipComments: true },
            ],
        },
    },
    {
        files: ['**/pages/**/*.vue'],
        rules: {
            'max-lines': [
                'error',
                { max: 300, skipBlankLines: true, skipComments: true },
            ],
        },
    },
    {
        files: ['**/*.{test,spec}.{ts,tsx}'],
        rules: {
            'max-lines': 'off',
            'max-lines-per-function': 'off',
        },
    },
);
