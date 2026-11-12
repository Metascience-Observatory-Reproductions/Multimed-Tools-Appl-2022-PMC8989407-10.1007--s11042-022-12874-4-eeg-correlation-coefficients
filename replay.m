% Regenerate Table 2 of PMC8989407 (Multimedia Tools and Applications 81, 30841-30879, 2022).
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same Mersenne Twister state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word, as Octave expects); the first
% two draws are then 0.8147 and 0.9058, MATLAB's well-known first values.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
first = rand(1, 2);   % check: 0.8147 0.9058 (counted among the 2395 earlier draws)
rand(2393, 1);        % the rest of the 2395 earlier draws, discarded

lo    = [0.78 0.60 0.92  0.85 0.96];    % PSO-DCN, GWO-DCN, DPE-EWA-DCN, EFO-DCN, DS-EFO-DCN
width = [0.06 0.14 0.038 0.06 0.029];
G = zeros(198, 5);
for s = 1:9
  R = rand(22, 5);
  G((s-1)*22 + (1:22), :) = lo + R .* width;   % one 22 x 5 block per subject
end

P = dlmread('table2.csv', ',', 1, 0);   % Subject, Electrodes, five method columns
P = P(:, 3:7);
same = round(1e5 * G) == round(1e5 * P);
claimed = true(198, 5);
claimed(5*22 + [21 22], :) = false;     % Subject 6, electrodes 21-22 (not reproduced)

fprintf('first draws: %.4f %.4f\n', first);
for s = 1:9
  k = (s-1)*22 + (1:22);
  fprintf('Subject %d: %3d of 110 cells equal the generated value at 5 decimals\n', s, nnz(same(k, :)));
end
fprintf('\n%d of %d claimed cells of Table 2 reproduced exactly at 5 decimals in MATLAB/Octave.\n', ...
        nnz(same & claimed), nnz(claimed));
